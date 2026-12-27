# Discussion 1 · What breaks when registration changes?

A class defines shared structure and behavior. A specific student with roll number SE-031 is an object. The semester is an attribute. Enrolling in a course is an operation.

The original RegistrationPage searches courses, calculates fees, writes SQL and sends email. Its responsibilities have low cohesion because four unrelated changes can require editing the same page. It also has high coupling because it must understand both a database schema and a vendor API.

| Change | Where the change belongs | How to check it |
| --- | --- | --- |
| Search by course code | Course catalog | Search for a valid and a missing code |
| Finance revises rates | Fee policy | Price the same course under two policies |
| Database provider changes | Repository implementation | Save and retrieve the same enrollment |
| Email API changes | Notification adapter | Check that a successful enrollment produces one confirmation |

The page should collect input and display the result. A registration service checks the course and coordinates the enrollment. It calls a fee policy, saves the registration and then requests confirmation. A failed confirmation should be retried separately so a student never has to enroll twice.

**Cohesion** asks whether the work inside a module belongs together. **Coupling** asks what one module needs to know about another. For example, a course knows its credit hours. It can remain unchanged when finance switches to a flat fee because the policy owns that calculation.

The [working example](../Assignment_01_University_LMS/) uses an in-memory catalog and registration store. Its confirmation callback can be replaced with a list during testing.
