# Task 01 · Spot the SOLID violation

**Khawaja Absar Ali · 2025-SE-31 · SEC-532**  
SOLID Principles Lecture, slide 15 · University Student Management System

## 1. Which principle does StudentManager violate most clearly?

The **Single Responsibility Principle (SRP)** says that a class should have one reason to change. In the original design, a change to tuition rates and a change to the email template both require edits to `StudentManager`. Those decisions belong to different parts of the university.

## 2. What responsibilities does the class combine?

| Original method | Responsibility | New owner | Example change |
| --- | --- | --- | --- |
| `add_student` | Coordinate registration | `RegistrationService` | Require approval before enrollment |
| `calculate_fee` | Calculate tuition | `FeeCalculator` | Revise the rate per credit |
| `send_email` | Prepare the confirmation | `EmailService` | Update the welcome message |
| `save_to_database` | Store student records | `StudentRepository` | Change the database schema |

## 3. Why is maintenance difficult?

The original class mixes business rules with database and communication details. If the finance team wants to reuse the fee calculation in a tuition estimator, it must depend on a class that also handles registration and email. As the system grows, unrelated edits accumulate in that class and make it harder to tell which behavior needs retesting.

## 4. How does the refactoring work?

[main.py](main.py) passes three collaborators into `RegistrationService`. The service coordinates the steps in this order.

1. Calculate the fee using the lecture formula. For 15 credits, the fee is 15 × 1,000 = 15,000.
2. Save the student to SQLite. The roll number is unique, so a duplicate insert fails here.
3. Preview the confirmation only after a successful save, then return the fee.

The demo uses an in-memory database that disappears when the program ends. Email is simulated in the terminal. The example assumes whole, non-negative credits and allows zero credits.

## 5. Do separate classes improve this design?

Yes. A fee change can be tested without opening a database, and a new email template leaves the SQL untouched. The trade-off is extra setup when creating the service. Keeping the registration sequence in one place makes that cost manageable.

## Run and verify

Use Python 3.9 or newer with the standard library. From the repository root, run

```sh
cd SOLID_Principles/Task_01_Student_Management
python main.py
python -m unittest -v
```

Use `python3` if that is the Python launcher on your system.

Expected demo output

```text
Email preview for sara@example.org
Welcome, Sara! Your semester fee is 15,000.
```

The [four tests](test_main.py) cover the fee formula, invalid credits, successful registration, and duplicate registration without a second confirmation.
