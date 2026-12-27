# Discussion 2 · Sharing person details

Define name, email and contact number once on Person. Both Student and Teacher inherit these fields. A function that displays a person's contact details can accept either subtype.

| Class | Additional information | Example |
| --- | --- | --- |
| Student | Roll number and semester | SE-031, semester 3 |
| Teacher | Employee ID | T-04 |
| Course | Code, title, credits and teacher reference | SEC-532, Software Design and Architecture, 3 credits |
| Registration | Student, course and fee at enrollment | SE-031 takes SEC-532 |

A teacher's courses come from the catalog. A student's courses come from registrations. Keeping separate editable lists on both people would allow a dropped course to remain on one list.

**Choosing the relationship**

- A student is a person. Inheritance lets students and teachers share contact behavior. If one person can hold both roles simultaneously, compose a person with multiple roles instead.
- A course has lessons. The course creates and owns its lesson records, an example of composition.
- A registration references an existing student and course. Dropping it leaves both objects intact, so these links are associations.
- The registration service uses a fee policy. Passing a function into the service lets the caller change pricing without subclassing the service.

See [the implementation](../Assignment_01_University_LMS/lms.py) and [tests](../Assignment_01_University_LMS/test_lms.py).
