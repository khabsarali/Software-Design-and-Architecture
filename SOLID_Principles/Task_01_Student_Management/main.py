"""Slide 15: separate the four responsibilities of StudentManager."""

from dataclasses import dataclass
import sqlite3


@dataclass(frozen=True)
class Student:
    roll_number: str
    name: str
    email: str
    credits: int

    def __post_init__(self):
        if type(self.credits) is not int or self.credits < 0:
            raise ValueError("Credits must be a non-negative integer")


class FeeCalculator:
    def calculate_fee(self, student: Student) -> int:
        return student.credits * 1000


class StudentRepository:
    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_number TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                credits INTEGER NOT NULL
            )
        """)

    def save_to_database(self, student: Student) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO students (roll_number, name, email, credits) VALUES (?, ?, ?, ?)",
                (student.roll_number, student.name, student.email, student.credits),
            )


class EmailService:
    def send_email(self, student: Student, fee: int) -> None:
        print(f"Email preview for {student.email}")
        print(f"Welcome, {student.name}! Your semester fee is {fee:,}.")


class RegistrationService:
    def __init__(self, repository: StudentRepository, fees: FeeCalculator, email: EmailService):
        self.repository = repository
        self.fees = fees
        self.email = email

    def add_student(self, student: Student) -> int:
        fee = self.fees.calculate_fee(student)
        self.repository.save_to_database(student)
        self.email.send_email(student, fee)
        return fee


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    try:
        registration = RegistrationService(
            StudentRepository(connection), FeeCalculator(), EmailService()
        )
        registration.add_student(Student("SE-001", "Sara", "sara@example.org", 15))
    finally:
        connection.close()
