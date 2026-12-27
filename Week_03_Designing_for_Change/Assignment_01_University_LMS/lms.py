"""A small, in-memory university learning management system."""

from dataclasses import dataclass, field
from typing import Callable


@dataclass(frozen=True)
class Person:
    name: str
    email: str
    contact_number: str

    def contact(self) -> str:
        return f"{self.name} <{self.email}> ({self.contact_number})"


@dataclass(frozen=True)
class Student(Person):
    roll: str
    semester: int


@dataclass(frozen=True)
class Teacher(Person):
    employee_id: str


@dataclass(frozen=True)
class Lesson:
    title: str
    content: str


@dataclass(frozen=True)
class Course:
    code: str
    title: str
    credits: int
    teacher: Teacher
    _lessons: list[Lesson] = field(default_factory=list, init=False, compare=False)

    def __post_init__(self):
        if self.credits <= 0:
            raise ValueError("Credits must be positive")

    def publish(self, teacher: Teacher, title: str, content: str):
        if teacher != self.teacher:
            raise PermissionError("Only the assigned teacher can publish")
        self._lessons.append(Lesson(title, content))

    @property
    def lessons(self) -> tuple[Lesson, ...]:
        return tuple(self._lessons)


class Catalog:
    def __init__(self, courses: list[Course]):
        self._courses = {course.code: course for course in courses}
        if len(self._courses) != len(courses):
            raise ValueError("Duplicate course code")

    def find(self, code: str) -> Course:
        if code not in self._courses:
            raise ValueError("Unknown course")
        return self._courses[code]

    def taught_by(self, teacher: Teacher) -> list[Course]:
        return [c for c in self._courses.values() if c.teacher == teacher]


@dataclass(frozen=True)
class Registration:
    student: Student
    course: Course
    fee: int


class RegistrationService:
    def __init__(self, catalog: Catalog, price: Callable[[Course], int],
                 notify: Callable[[Registration], None]):
        self.catalog = catalog
        self.price = price
        self.notify = notify
        self._records: dict[tuple[str, str], Registration] = {}

    def enroll(self, student: Student, code: str) -> Registration:
        course = self.catalog.find(code)
        key = (student.roll, code)
        if key in self._records:
            raise ValueError("Already enrolled")
        fee = self.price(course)
        if fee < 0:
            raise ValueError("Negative fee")
        record = Registration(student, course, fee)
        self._records[key] = record
        self.notify(record)
        return record

    def drop(self, student: Student, code: str):
        if self._records.pop((student.roll, code), None) is None:
            raise ValueError("No active enrollment")

    def courses_for(self, student: Student) -> list[Course]:
        return [r.course for r in self._records.values() if r.student.roll == student.roll]

    def credits_for(self, student: Student) -> int:
        return sum(c.credits for c in self.courses_for(student))

    def lessons_for(self, student: Student, code: str) -> tuple[Lesson, ...]:
        record = self._records.get((student.roll, code))
        if record is None:
            raise PermissionError("Enroll before reading lessons")
        return record.course.lessons
