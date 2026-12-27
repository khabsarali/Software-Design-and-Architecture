# Task 5. Define behavior

- `Student.register(course: Course): Enrollment` creates an active enrollment dated today if a seat is available. A full course rejects the request before creating a record.
- `Course.hasAvailableSeat(): Boolean` counts active enrollments and compares the count with capacity.
- `Enrollment.cancel(): void` marks an active record as cancelled. This model assumes that cancelled records remain available and no longer occupy seats. Additional cancellation restrictions are outside the brief.

[View the shared class diagram](../2025-SE-31_Lab03_Registration.pdf) · [Lab index](../../)
