# Task 3 — Should different reasons to change always trigger a split?

**I disagree with “whenever.”** Independent changes are a reason to review a boundary. I would split policies when doing so makes the next change easier to isolate and leaves a clear owner for the whole operation.

Consider a request to change the invoice layout without changing checkout. A formatter can handle that change independently. Now consider a rule that the amount in a confirmation must match the accepted order total. Recalculating the amount in separate services would give the two values a chance to diverge.

| Design question | Decision for order confirmation |
| --- | --- |
| Coupling | Give the formatter the order and return text. Avoid making every caller coordinate four collaborators. |
| Deployment | Keep these classes in one application. A separate deployment would introduce network failures and retries without an identified need for independent releases. |
| Team ownership | If compliance owns the audit fields, give that team a clear audit interface. Two teams can maintain different modules in the same repository. |
| Abstraction level | The customer sees one operation, confirming an order. At the implementation level, invoice rendering and validation have distinct purposes. |
| Orchestration | Keep the sequence in OrderService. Otherwise each caller must remember to validate before sending a confirmation and recording success. |

I would keep related checks for a valid order together even if their rules change on different dates. I would reconsider a separate audit service if several applications needed the same independently managed retention policy. That decision would also require a plan for delivery failures and duplicate records.
