"""Compare the lecture's stamp and data coupling examples."""
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    roll_no: str
    credit_hours: int


def fee_before(student: Student) -> int:
    return student.credit_hours * 5000


def calculate_fee(credit_hours: int) -> int:
    return credit_hours * 5000


def register_student(student: Student) -> int:
    return calculate_fee(student.credit_hours)


if __name__ == "__main__":
    for hours in (0, 1, 18):
        student = Student("Ali", "SE-101", hours)
        assert register_student(student) == fee_before(student) == hours * 5000
        print(f"{hours} credit hours -> PKR {register_student(student):,}")
