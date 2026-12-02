# Lab 06 — Cohesion Refactoring

Student name: [To be supplied]

Roll number: [To be supplied]

## Task 1 — Diagnosis

HostelSuperSystem exhibits coincidental cohesion because unrelated tasks are placed together without a common functional purpose. Cooking breakfast, repairing Wi-Fi and calculating salaries require different data and expertise. Changing one responsibility forces unnecessary retesting of the shared class. Separating responsibilities reduces this maintenance burden.

| Class | Attributes | Operations | Cohesion |
|---|---|---|---|
| StudentServices | studentName, studentRollNo, roomNumber | assignRoomToStudent(), issueGymMembershipCard() | Informational (student service record) |
| MessManagement | breakfastMenu, vegetableStockKg | cookDailyBreakfast(), orderVegetablesFromMarket() | Informational |
| FinanceAndBilling | electricityUnitsUsed, feeAmountPaid, wardenMonthlyPay | generateElectricityBill(), calculateWardenSalary(), printStudentFeeReceipt() | Informational (financial records) |
| FacilityMaintenance | wifiRouterStatus | repairBrokenWiFiRouter() | Functional |

## Task 2 — Before

```mermaid
classDiagram
class HostelSuperSystem {
-studentName
-studentRollNo
-roomNumber
-breakfastMenu
-vegetableStockKg
-electricityUnitsUsed
-feeAmountPaid
-wifiRouterStatus
-wardenMonthlyPay
+assignRoomToStudent()
+cookDailyBreakfast()
+generateElectricityBill()
+issueGymMembershipCard()
+repairBrokenWiFiRouter()
+calculateWardenSalary()
+printStudentFeeReceipt()
+orderVegetablesFromMarket()
}
```

## After

```mermaid
classDiagram
class StudentServices {
-studentName
-studentRollNo
-roomNumber
+assignRoomToStudent()
+issueGymMembershipCard()
}
class MessManagement {
-breakfastMenu
-vegetableStockKg
+cookDailyBreakfast()
+orderVegetablesFromMarket()
}
class FinanceAndBilling {
-electricityUnitsUsed
-feeAmountPaid
-wardenMonthlyPay
+generateElectricityBill()
+calculateWardenSalary()
+printStudentFeeReceipt()
}
class FacilityMaintenance {
-wifiRouterStatus
+repairBrokenWiFiRouter()
}
FinanceAndBilling "1" -- "0..*" StudentServices : handles fees
MessManagement "1" -- "0..*" StudentServices : serves residents
FacilityMaintenance "1" -- "0..*" StudentServices : supports rooms
```

## Task 3 — Sequential cohesion

```mermaid
flowchart TD
 S((Start)) --> A[Determine ingredients from breakfast menu]
 A -->|Required quantities| B[Compare requirements with vegetable stock]
 B -->|Purchase quantities| C[Order vegetables from market]
 C -->|Received ingredients and updated stock| D[Cook daily breakfast]
 D -->|Prepared breakfast| E(((End)))
```

Each step passes its output to the next step; the workflow assumes any required ingredients are received before cooking. These intermediate activities refine the two original mess operations.

## Reflection

High cohesion makes each module easier to understand because its responsibilities are focused. Changes to the mess menu can be tested within MessManagement without unnecessarily modifying unrelated modules. Clear interfaces also make future extensions easier to maintain.

## Submission notes

The four classes and their association multiplicities are proposed design assumptions. Mermaid previews are provided; standalone PNG/PDF exports and student details remain pending.
