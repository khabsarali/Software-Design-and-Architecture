# Task 01 · Discussion and diagram selection

## Structure and behavior

| Slide | Question | Answer |
| --- | --- | --- |
| 1 | Can a class diagram give the exact enrollment order? | No. It shows which objects are related. A sequence diagram shows that checking seats precedes saving. |
| 2 | Why model a system? | A model lets people test a specific idea before implementation. For example, a full-course branch exposes what the student sees when registration fails. |
| 3 | Which view shows a booking moving from Pending to Approved? | A state machine identifies the event that changes the booking and any conditions for approval. |
| 4 | Is a Student–Course association a message? | No. The link describes a relationship without specifying who calls whom or when. |
| 5 | Which is the participant? | RegistrationService is the participant. The request checkSeats() is a message. |
| 6 | Is clicking a blue button a use case? | Usually no. Register for Course is the goal. Clicking is one possible interface step. |
| 7 | Must Course send a message to Student? | No. A service could query Course and return the result through the portal. |
| 8 | Can a reply precede its request? | No. A reply depends on the corresponding call. An earlier notification would be a separate interaction. |
| 9 | What does [seats available] mean? | It is a guard. Follow that branch only when the remaining seat count exceeds zero. |
| 10 | Can a rejected request become confirmed automatically? | The given model provides no such transition. A new request or an explicit reconsideration rule would be needed. |

## Slide 11 · Library borrowing challenge

| Question | Diagram | Example |
| --- | --- | --- |
| Who can borrow? | Use case | A member initiates Borrow Book. |
| What represents a loan? | Class | A Loan connects a Member with a BookCopy and stores a due date. |
| Which decisions affect checkout? | Activity | An available copy can be issued. An unavailable copy leads to a notice. |
| How does a loan change? | State machine | An active loan becomes overdue when the deadline passes without a return. |
| Which ATM and bank messages come first? | Sequence | The ATM requests a withdrawal before the bank returns its decision. |

## Slides 12–14 · Design review

- **12. Scope.** Leave payment out of course registration unless a stakeholder confirms a fee requirement. Record unresolved rules as questions.
- **13. Capacity.** Course supplies the seat count. RegistrationService checks that count before accepting a request. The portal displays its decision.
- **14. Approval.** Who has authority to approve, under what conditions, and which object handles the request? Identify the receiving operation and the resulting state before adding an approval message. For example, if an 18-credit limit applies, RegistrationService needs the current and proposed credit totals before it can confirm.
