# Lab 06 · Refactoring a hostel management system

**Khawaja Absar Ali** · **2025-SE-31**  
Software Design & Architecture (SEC-532) · BS Software Engineering · Semester 3

[Diagnosis](01-diagnosis/README.md) · [Class models](02-classes/README.md) · [Activity and C++ demo](03-activity/README.md) · [Submission](04-submission/README.md)

## Task 1 · Cohesion diagnosis and grouping

`HostelSuperSystem` exhibits **coincidental cohesion** because its eight operations share a campus location but no single purpose. Cooking breakfast uses a menu and vegetable stock, while repairing a router needs only its status. A menu change forces developers to revisit the same class that handles payroll and room assignments. That shared boundary makes it harder to decide which tests to rerun and increases the chance of breaking an unrelated service.

| Class | Attributes | Operations | Cohesion |
|---|---|---|---|
| StudentServices | studentName, studentRollNo, roomNumber | assignRoomToStudent(), issueGymMembershipCard() | Informational |
| MessManagement | breakfastMenu, vegetableStockKg | cookDailyBreakfast(), orderVegetablesFromMarket() | Informational |
| FinanceAndBilling | electricityUnitsUsed, feeAmountPaid, wardenMonthlyPay | generateElectricityBill(), calculateWardenSalary(), printStudentFeeReceipt() | Informational |
| FacilityMaintenance | wifiRouterStatus | repairBrokenWiFiRouter() | Functional |

## Task 2 · Class diagrams

### A · Original design

![HostelSuperSystem before refactoring](02-classes/before.png)

### B · Four focused classes

![Resident services linked to the kitchen, ledger and network service](02-classes/after.png)

## Task 3 · Sequential cohesion

![A breakfast plan becomes an ingredient requirement, reserved stock and a prepared meal](03-activity/breakfast.png)

## Reflection

Changing the breakfast menu now affects only the kitchen and its tests. I can check a router repair by inspecting the connection status without creating a student payment or calculating a salary. The named hand-offs also make it easier to find a mistake, since I can check the required kilograms before investigating the stock calculation.
