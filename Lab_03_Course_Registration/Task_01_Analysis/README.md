# Task 1 · Read the scenario

Underlined terms are nouns. **Bold text** marks actions and rules.

| Requirement | Annotated scenario |
| --- | --- |
| FR-01 | A <ins>student</ins> **has a unique** <ins>student ID</ins> and a <ins>name</ins>. |
| FR-02 | A <ins>course</ins> **is identified by** its <ins>code</ins> and **has** a <ins>title</ins>, <ins>credit hours</ins> and <ins>capacity</ins>. |
| FR-03 | When a student **registers**, the system **creates** an <ins>enrollment</ins> with a <ins>registration date</ins> and <ins>status</ins>. |
| FR-04 | A student **may have no enrollments or several**. |
| FR-05 | A course **can have zero or many enrollments**. |
| FR-06 | Each enrollment **belongs to exactly one student and refers to exactly one course**. |
| FR-07 | A student **can cancel an existing enrollment**. |
| FR-08 | A course **must have an available seat before accepting a registration**. |

The model covers one semester. A seat is counted from capacity and active registrations. Neither a semester record nor individual seat objects are needed for these rules.

[Continue to the class model](../Tasks_02-09_Class_Diagram/)
