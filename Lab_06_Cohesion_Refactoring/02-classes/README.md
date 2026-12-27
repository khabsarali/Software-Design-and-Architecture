# Task 2 · UML class models

The upper compartment names the class. The middle lists private attributes (−) and the lower lists public operations (+). The [C++ header](hostel.hpp) adds parameters, constructors and inspection methods for testing.

## A · Before refactoring

![One class with nine attributes and eight operations](before.png)

[Original draw.io model](before.drawio)

## B · After refactoring

![Four classes connected by three associations](after.png)

[Refactored draw.io model](after.drawio)

Each StudentServices instance represents one student in the current hostel period. The model assumes one kitchen, one ledger and one network service per hostel. Each serves zero or more residents, so the resident end reads `0..*` and each service end reads `1`. The demonstration uses one resident and one payment.
