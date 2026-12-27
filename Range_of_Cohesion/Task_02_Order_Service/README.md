# Task 2 — Review OrderService

**Answer A** (slides 19–20). Extract the four policies into collaborators and keep the order confirmation workflow in one place.

Changing the invoice layout should require editing only the formatter. Renaming the original class (B) leaves the same responsibilities together. A class per method (C) could scatter related validation rules. Flags (D) introduce additional paths, including combinations that could skip required work.

## Applying the review checklist

| Owner | Reason to change | Input and result |
| --- | --- | --- |
| OrderValidator | Order acceptance rules | Checks an order and rejects invalid input. |
| InvoiceFormatter | Invoice layout | Converts an accepted order into text. |
| ConfirmationMailer | Delivery or message wording | Queues a message for the recipient. |
| AuditLog | Audit record requirements | Records the confirmed order ID. |
| OrderService | Confirmation sequence | Coordinates the four steps in order. |

The service passes only the recipient and invoice to the mailer and only the ID to the audit log. A caller makes one call to confirm an order. Validation runs first so a rejected order produces no confirmation or successful audit entry.

## Run the example

From this directory, use a C++17 compiler.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o orders
./orders
```

On Windows PowerShell, run `.\\orders.exe` after compiling.

```text
Order confirmed. Invoice #42 - 1250 cents
Passed 1 valid and 4 invalid order checks.
```

[main.cpp](main.cpp) checks the recipient, invoice text and audit ID for a valid order. It then rejects a nonpositive ID, zero total, negative total and missing recipient. These sample rules illustrate the design. The outbox and audit log live in memory, so the example sends no real email and keeps no permanent records.
