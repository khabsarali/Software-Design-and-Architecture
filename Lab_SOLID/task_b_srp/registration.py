from dataclasses import dataclass, field
from typing import Protocol

PRICE_PER_SEAT = 1000


@dataclass(frozen=True)
class Registration:
    student: str
    event: str
    seats: int

    def __post_init__(self):
        if self.seats < 1:
            raise ValueError("At least one seat is required")


class FeePolicy(Protocol):
    def calculate(self, seats: int, category: str) -> int: ...


class FeeCalculator:
    def calculate(self, seats: int, category: str) -> int:
        total = seats * PRICE_PER_SEAT
        return total - total * 20 // 100 if category == "student" else total


class RegistrationRepository(Protocol):
    def save(self, registration: Registration) -> None: ...


@dataclass
class InMemoryRepository:
    records: list[Registration] = field(default_factory=list)

    def save(self, registration: Registration) -> None:
        self.records.append(registration)
        print("Saving registration:", registration.student, registration.event)
