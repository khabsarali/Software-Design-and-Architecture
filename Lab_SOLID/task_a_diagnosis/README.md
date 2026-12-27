# Task A — Design note and diagnosis

Khawaja Absar Ali · 2025-SE-31 · SEC-532

## Baseline

Run `python task_a_diagnosis/starter.py` from the lab directory. The [original program](starter.py) charges Ayesha PKR 1,600 for two Tech Symposium seats, prints a save message and confirms by email. The [recorded output](output.txt) shows the discounted total as 1600.0. The refactoring uses whole rupees because the specified discount is exactly PKR 200 per seat.

The starter only prints a save message. It drops the seat count from that message and stores no record. An unknown payment string also skips both branches and still produces a confirmation.

## Design review

| Principle | Problem in starter code | Proposed correction |
|---|---|---|
| Single responsibility | `RegistrationManager.register()` contains `seats * 1000 * 0.8`, payment logic, a simulated save and an email call. Changing pricing or storage requires editing the same method. | Give fee calculation, payment, persistence and notification separate owners. Keep the order of operations in the service. |
| Open/closed | `elif payment == "cash"` in `register()` means every new provider adds another branch. | Call `PaymentMethod.process_payment(amount)`. A wallet supplies its own implementation. |
| Liskov substitution | `Ticket.refund()` promises a refund, yet `NonRefundableTicket.refund()` raises an exception. A client using the base contract can fail on a valid subtype. | Share event, seats and price. Define refund only on `RefundableTicket`. |
| Interface segregation | `SmartNotifier` requires three channels. `EmailNotifier.send_sms()` and `send_console()` raise `NotImplementedError`. | Expose just `Notifier.send(message)`. Each implementation handles one channel. |
| Dependency inversion | `RegistrationManager.__init__()` hardcodes `self.notifier = EmailNotifier()`. Switching channels requires changing the manager. | Construct collaborators in the driver and pass them into the service through typed contracts. |

## Refactored workflow

The driver supplies a fee policy, payment method, repository and notifier. The service calculates the amount, asks for payment, saves the student, event and seat count, then sends confirmation. A declined payment returns immediately so no record or message is produced.

The wallet demonstrates extension by adding a class. Constructor injection separately allows the driver to select that class and swap email for console. A test can also supply a declining payment without any provider-specific branches in the service.

Ticket prices represent the base fee. Registration applies the category discount separately. A client holding any ticket can read its price, while the refund example uses a known refundable instance.

See the [class diagram](../diagram.md) and [integration evidence](../task_g_tests/).
