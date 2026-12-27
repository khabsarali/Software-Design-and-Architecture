# Lab 03 · Student Course Registration System

**Khawaja Absar Ali · 2025-SE-31**  
Software Design and Architecture (SEC-532) · UAJK · Semester 3

| Lab work | Result |
| --- | --- |
| [Task 1](Task_01_Analysis/) | Annotated requirements and rules |
| [Tasks 2–9](Tasks_02-09_Class_Diagram/) | One UML class model, with a design decision for each step |
| [Questions 10–15](Questions_10-15/) | Six viva answers |

[View the PDF](Tasks_02-09_Class_Diagram/2025-SE-31_Lab03_Registration.pdf) · [Download the editable model](Tasks_02-09_Class_Diagram/2025-SE-31_Lab03_Registration.drawio)

## Model explanation

Student identifies a learner by ID and name. Course describes a semester offering with a code, title, credit hours and seat capacity. Enrollment represents one registration and stores its date and status. A direct link would leave no separate record to cancel when a student drops one course but keeps another.

A student can have zero or more enrollments (0..*), so a new student can exist before choosing any courses. A course can also have zero or more enrollments (0..*), even when registration has just opened. Each enrollment must identify exactly one student and one course. Before accepting a registration, the course checks whether active enrollments are below capacity. Cancelling an enrollment changes its status and frees the seat while preserving the original date.
