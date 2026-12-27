# Task 1 · Cohesion diagnosis and grouping

`HostelSuperSystem` exhibits **coincidental cohesion** because its eight operations share a campus location but no single purpose. Cooking breakfast uses a menu and vegetable stock, while repairing a router needs only its status. A menu change forces developers to revisit the same class that handles payroll and room assignments. That shared boundary makes it harder to decide which tests to rerun and increases the chance of breaking an unrelated service.

| Class | Attributes | Operations | Cohesion |
|---|---|---|---|
| StudentServices | studentName, studentRollNo, roomNumber | assignRoomToStudent(), issueGymMembershipCard() | Informational |
| MessManagement | breakfastMenu, vegetableStockKg | cookDailyBreakfast(), orderVegetablesFromMarket() | Informational |
| FinanceAndBilling | electricityUnitsUsed, feeAmountPaid, wardenMonthlyPay | generateElectricityBill(), calculateWardenSalary(), printStudentFeeReceipt() | Informational |
| FacilityMaintenance | wifiRouterStatus | repairBrokenWiFiRouter() | Functional |

## Why these boundaries work

- **StudentServices** keeps one resident record. The room assignment supplies the room printed on the gym card.
- **MessManagement** maintains a kitchen inventory. Ordering replenishes it and breakfast preparation consumes it.
- **FinanceAndBilling** represents one accounting period. Billing, payments and payroll are separate entries in that ledger. This is the broadest grouping under the four-class limit. If payroll gains its own rules, it is the first candidate for extraction.
- **FacilityMaintenance** has one purpose, restoring connectivity.

[Compare the models](../02-classes/README.md)
