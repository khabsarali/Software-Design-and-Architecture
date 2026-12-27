import unittest

from lms import Catalog, Course, Person, RegistrationService, Student, Teacher


class LearningTests(unittest.TestCase):
    def setUp(self):
        self.teacher = Teacher("Sara", "s@example.edu", "100", "T1")
        self.student = Student("Ali", "a@example.edu", "101", "S1", 3)
        self.course = Course("SDA", "Design", 3, self.teacher)
        self.catalog = Catalog([self.course, Course("OS", "Systems", 4, self.teacher)])
        self.sent = []
        self.service = RegistrationService(self.catalog, lambda c: 1500 * c.credits,
                                           self.sent.append)

    def test_people_and_teaching(self):
        for person in (self.student, self.teacher):
            self.assertIsInstance(person, Person)
            self.assertIn(person.email, person.contact())
        self.assertEqual([c.code for c in self.catalog.taught_by(self.teacher)], ["SDA", "OS"])

    def test_duplicate(self):
        record = self.service.enroll(self.student, "SDA")
        with self.assertRaises(ValueError):
            self.service.enroll(self.student, "SDA")
        self.assertEqual(self.sent, [record])

    def test_invalid_course(self):
        with self.assertRaises(ValueError):
            self.service.enroll(self.student, "UNKNOWN")
        self.assertEqual(self.sent, [])
        self.assertEqual(self.service.credits_for(self.student), 0)

    def test_catalog_rules(self):
        with self.assertRaises(ValueError):
            Catalog([self.course, self.course])
        with self.assertRaises(ValueError):
            Course("X", "Invalid", 0, self.teacher)

    def test_policy_change(self):
        first = self.service.enroll(self.student, "SDA")
        self.service.price = lambda course: 2000
        second = self.service.enroll(self.student, "OS")
        self.assertEqual((first.fee, second.fee), (4500, 2000))
        self.assertEqual(self.service.credits_for(self.student), 7)

    def test_invalid_price(self):
        self.service.price = lambda course: -1
        with self.assertRaises(ValueError):
            self.service.enroll(self.student, "OS")
        self.assertEqual(self.service.courses_for(self.student), [])

    def test_publishing(self):
        other = Teacher("Sam", "sam@example.edu", "102", "T2")
        with self.assertRaises(PermissionError):
            self.course.publish(other, "Intro", "Text")
        self.assertEqual(self.course.lessons, ())

    def test_lesson_access(self):
        other = Student("Noor", "n@example.edu", "104", "S2", 3)
        self.service.enroll(self.student, "SDA")
        self.course.publish(self.teacher, "Intro", "Text")
        self.assertEqual(self.service.lessons_for(self.student, "SDA")[0].content, "Text")
        with self.assertRaises(PermissionError):
            self.service.lessons_for(other, "SDA")
        self.service.drop(self.student, "SDA")
        with self.assertRaises(PermissionError):
            self.service.lessons_for(self.student, "SDA")
        self.assertEqual(self.service.credits_for(self.student), 0)
        with self.assertRaises(ValueError):
            self.service.drop(self.student, "SDA")
        self.assertIs(self.catalog.find("SDA"), self.course)
