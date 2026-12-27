# Campus event registration

Dashed arrows to interfaces show Python structural conformance. A class satisfies a protocol by providing its required operation.

```mermaid
classDiagram
    direction TB
    class RegistrationService {
        +register(registration, category) bool
    }
    class Registration {
        +str student
        +str event
        +int seats
    }
    class FeePolicy {
        <<interface>>
        +calculate(seats, category) int
    }
    class PaymentMethod {
        <<interface>>
        +process_payment(amount) bool
    }
    class RegistrationRepository {
        <<interface>>
        +save(registration)
    }
    class Notifier {
        <<interface>>
        +send(message)
    }
    RegistrationService ..> Registration : accepts
    RegistrationService --> FeePolicy
    RegistrationService --> PaymentMethod
    RegistrationService --> RegistrationRepository
    RegistrationService --> Notifier
    FeePolicy <|.. FeeCalculator
    PaymentMethod <|.. CardPayment
    PaymentMethod <|.. CashPayment
    PaymentMethod <|.. WalletPayment
    RegistrationRepository <|.. InMemoryRepository
    InMemoryRepository o-- "0..*" Registration : stores
    Notifier <|.. EmailNotifier
    Notifier <|.. ConsoleNotifier
```

## Ticket hierarchy

Both ticket types share the base seat price used by the fee calculator. Only the refundable subtype offers a refund.

```mermaid
classDiagram
    class Ticket {
        +str event
        +int seats
        +price() int
    }
    Ticket <|-- RefundableTicket
    Ticket <|-- NonRefundableTicket
    RefundableTicket : +refund()
```
