# Lecture workflow questions

## Student login

Validation is an action that computes a result. “Credentials valid?” is a decision because it routes that result. An invalid attempt can return to the same input step.

```mermaid
flowchart TD
    A((Start)) --> B(Open login page) --> C(Enter credentials) --> D(Validate credentials) --> E{Valid?}
    E -->|Yes| F(Display dashboard) --> Z((End))
    E -->|No| G(Display error) --> H{Retry?}
    H -->|Yes| C
    H -->|No| Z
```

## Course registration

The first decision checks eligibility. Only eligible students need a seat check. Combining the conditions could send an ineligible student to the waitlist. The diagram ends at the offer because joining is optional.

```mermaid
flowchart TD
    A((Start)) --> B(Select course) --> C(Check prerequisites) --> D{Met?}
    D -->|No| E(Reject registration)
    D -->|Yes| F(Check capacity) --> G{Seat available?}
    G -->|Yes| H(Confirm registration)
    G -->|No| I(Offer waitlist)
    E --> J(Display result)
    H --> J
    I --> J
    J --> K((End))
```

## Order processing

Filling and billing start together. Rush and regular delivery are alternatives, so they merge before synchronization. Closing the order requires one delivery path and receipt of payment.

```mermaid
flowchart TD
    A(Receive order) --> B[Fork]
    B --> C(Fill order) --> D{Rush?}
    B --> E(Send invoice) --> F(Receive payment)
    D -->|Yes| G(Arrange overnight delivery)
    D -->|No| H(Arrange regular delivery)
    G --> I{Merge}
    H --> I
    I --> J[Join]
    F --> J
    J --> K(Close order)
    classDef bar fill:#122e47,color:#fff,stroke:#122e47
    class B,J bar
```
