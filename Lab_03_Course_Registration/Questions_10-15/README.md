# Questions 10–15 · Viva answers

### 10. Why create an enrollment record?

A student may register for two courses on different dates and later drop just one. Each enrollment keeps its own date and status, so cancelling one leaves the other unchanged.

### 11. Can a student have no courses?

Yes. The `0..*` beside Enrollment on the Student association includes zero. The `1` beside Student requires every enrollment to have one student.

### 12. Can a course have no students?

Yes. The `0..*` beside Enrollment on the Course association allows an empty course. The `1` beside Course requires every enrollment to refer to one course.

### 13. Where do the date and status belong?

Enrollment owns both fields. Storing them on Student would mix different courses, while storing them on Course would mix different students.

### 14. Which operations cancel a registration and check seats?

`Enrollment.cancel()` changes the selected record from Active to Cancelled. `Course.hasAvailableSeat()` returns true when the active enrollment count is less than capacity.

### 15. Does the diagram show message order?

No. A class diagram shows structure, including which operations a class offers. A sequence diagram would show when objects call those operations and in what order.

[View the diagram](../Tasks_02-09_Class_Diagram/2025-SE-31_Lab03_Registration.pdf)
