import sqlite3
import unittest
from unittest.mock import Mock

from main import EmailService, FeeCalculator, RegistrationService, Student, StudentRepository


class StudentTests(unittest.TestCase):
    def test_fee_uses_lecture_rate(self):
        for credits, expected in [(0, 0), (1, 1000), (15, 15000)]:
            with self.subTest(credits=credits):
                student = Student("SE-001", "Sara", "sara@example.org", credits)
                self.assertEqual(FeeCalculator().calculate_fee(student), expected)

    def test_invalid_credits(self):
        for credits in [-1, 2.5, True]:
            with self.subTest(credits=credits), self.assertRaises(ValueError):
                Student("SE-001", "Sara", "sara@example.org", credits)


class RegistrationTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.email = Mock(spec=EmailService)
        self.service = RegistrationService(
            StudentRepository(self.db), FeeCalculator(), self.email
        )
        self.student = Student("SE-001", "Sara", "sara@example.org", 15)

    def test_registration_stores_student_and_sends_correct_fee(self):
        self.assertEqual(self.service.add_student(self.student), 15000)
        row = self.db.execute("SELECT roll_number, name, email, credits FROM students").fetchone()
        self.assertEqual(row, ("SE-001", "Sara", "sara@example.org", 15))
        self.email.send_email.assert_called_once_with(self.student, 15000)

    def test_duplicate_registration_does_not_send_another_email(self):
        self.service.add_student(self.student)
        with self.assertRaises(sqlite3.IntegrityError):
            self.service.add_student(self.student)
        self.email.send_email.assert_called_once_with(self.student, 15000)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM students").fetchone()[0], 1)
