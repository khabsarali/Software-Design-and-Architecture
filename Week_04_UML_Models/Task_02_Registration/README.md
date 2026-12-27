# Task 02 · Find the missing step

A class has one seat left. Two students apply in succession. Saving each request immediately would give both students a confirmation. **RegistrationService must check availability before it saves an enrollment.** It also checks the registration window and, as an additional assumption, prevents a second active enrollment for the same student and course.

## Trace one student across five views

**Use case.** A signed-in student selects a course in the portal to register for it. Success adds the course to the student's schedule. Failure explains the reason and leaves the schedule and capacity unchanged.

**Class view.** Each confirmed enrollment links one student to one course. The service keeps the confirmed records.

```mermaid
classDiagram
    class Student {
        +string studentId
    }
    class Course {
        +string courseCode
        +bool open
        +int seats
    }
    class Enrollment {
        +string studentId
        +string courseCode
        +Status status
    }
    class RegistrationService {
        +enroll(student, course) Status
        +count() int
    }
    Student "1" -- "0..*" Enrollment
    Course "1" -- "0..*" Enrollment
    RegistrationService o-- Enrollment
    RegistrationService ..> Course
```

**Sequence.** The service returns a result on every path. Only the success path consumes a seat.

```mermaid
sequenceDiagram
    actor Student
    participant Portal
    participant R as RegistrationService
    participant C as Course
    Student->>Portal: Select SDA
    Portal->>R: enroll(student, course)
    R->>C: Read open flag and remaining seats
    C-->>R: Window and capacity
    R->>R: Check for an existing enrollment
    alt Closed, duplicate or full
        R-->>Portal: Reject with reason
        Portal-->>Student: Show reason
    else Eligible
        R->>R: Save confirmed enrollment
        R->>C: Decrease seats by one
        R-->>Portal: Confirmed
        Portal-->>Student: Show confirmation
    end
```

**Activity.** This workflow shows the decision order in the example.

```mermaid
flowchart TD
    A((Start)) --> B[Select course] --> C{Registration open?}
    C -->|No| D[Report closed]
    C -->|Yes| E{Already enrolled?}
    E -->|Yes| F[Report duplicate]
    E -->|No| G{Seat available?}
    G -->|No| H[Report full]
    G -->|Yes| I[Save enrollment and consume one seat] --> J[Confirm]
    D --> K((End))
    F --> K
    H --> K
    J --> K
```

**State machine.** A rejected request ends without a saved enrollment. Dropping a course is a later event outside the registration demo.

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Confirmed : validate [open, unique and available]
    Requested --> Rejected : validate [closed, duplicate or full]
    Confirmed --> Dropped : student drops course
    Rejected --> [*]
    Dropped --> [*]
```

## Run the example

From this folder with a C++17 compiler, run

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o registration
./registration
```

Expected output is `All 4 registration checks passed.` The checks cover a closed window, the last available seat, a duplicate request and a second student facing a full course. They check the result, seat count and saved record count.

The example uses a single in-memory course instance per course code and processes requests one at a time. A multi-user portal would need to reserve the seat and save the record in one transaction.
