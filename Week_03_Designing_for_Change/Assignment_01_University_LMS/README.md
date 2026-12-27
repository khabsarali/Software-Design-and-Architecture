# Assignment 1 · University Learning Management System

Khawaja Absar Ali · 2025-SE-31 · SEC-532 · Week 3

Page 17 supplies the scenario only. This solution uses the registration example from the lecture and adds lesson publishing and reading to demonstrate an LMS workflow. All rates, contacts and course credits are illustrative.

## Run

From this directory, use Python 3.9 or later. Only the standard library is required.

```sh
python main.py
python -m unittest -v
```

On Linux use `python3` if needed. On Windows the `py` launcher also works.

## Expected demo output

```text
Instructor: Sara <sara@example.edu> (100)
Confirmed SEC-532 for ali@example.edu
Fee: PKR 4500 | Credits: 3
Cohesion: Group related responsibilities together.
Credits after dropping: 0
```

## Class relationships

```mermaid
classDiagram
    Person <|-- Student
    Person <|-- Teacher
    Teacher "1" <-- "0..*" Course : taught by
    Course "1" *-- "0..*" Lesson
    Catalog --> Course : indexes
    Registration --> Student
    Registration --> Course
    RegistrationService --> Catalog
    RegistrationService *-- Registration
```

[The model](lms.py) keeps contact details in Person and lesson ownership in Course. The catalog looks up courses by code. RegistrationService uses the roll number and course code as a unique key. Dropping the course removes access through the service and updates the credit total automatically.

[The demo](main.py) supplies pricing and confirmation functions. Changing the rate affects future registrations only. [The tests](test_lms.py) also replace the confirmation function with a list so they can check exactly which records triggered a message.

## Scope

The demo trusts the supplied identities and uses one teacher per course. It stores data in memory and prints confirmations locally. A real deployment would need authentication, persistent storage and notification retries. If a callback raises after enrollment, the registration remains recorded.
