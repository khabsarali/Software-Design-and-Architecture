# Individual assignment · Company management

[One-page report](Report.pdf) · Lecture 02, slide 30 · [Original submission](../../Assignment/Assignment_1.pdf)

A company assigns employees to client projects, tracks work and reviews expenses. The model also covers billing and staff availability.

## Ten conceptual classes

| Class | Why it belongs |
|---|---|
| Employee | Identifies the person responsible for work and expense claims. |
| Department | Groups employees who share a business function. |
| Client | Identifies the customer commissioning a project. |
| Project | Groups work for one client under a deadline. |
| Task | Tracks a single piece of work and its assignee. |
| Expense | Records a cost and the business reason for incurring it. |
| Invoice | States how much a client owes and when payment is due. |
| Payment | Records a receipt that reduces an outstanding invoice balance. |
| AttendanceRecord | Captures an employee's actual check-in and check-out times. |
| LeaveRequest | Tracks proposed time off and the manager's decision. |

## Three design classes

| Class | Attributes | Methods |
|---|---|---|
| Employee | employeeId, fullName, workEmail, department, jobTitle | updateProfile(), viewAssignedTasks(), submitLeaveRequest(), viewAttendance() |
| Project | projectId, projectName, clientId, startDate, deadline, status | createProject(), updateStatus(), assignTask(), calculateProgress() |
| Expense | expenseId, description, amount, expenseDate, category | recordExpense(), updateExpense(), submitForApproval(), generateExpenseSummary() |

## Abstraction decisions

I kept tasks separate from projects because a team can finish one task while others remain open. I separated payments from invoices so a client can settle one invoice in instalments. I left out payroll, tax filing and recruitment because they do not affect how a team assigns work or reviews expenses.

## Invented software object

ExpenseApprovalValidator checks for a positive amount, a description, a category and any required receipt. It tells the employee what to correct before a manager reviews the claim. A valid claim still needs a manager's decision.

## Run the validation example

From this directory, run the following commands with a C++17 compiler.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o demo
./demo
```

The example focuses on the validation step. Amounts use whole minor currency units. The caller supplies the receipt policy. A successful run prints `Expense checks passed`.
