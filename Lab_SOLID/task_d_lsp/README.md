# Task D — Liskov substitution

[tickets.py](tickets.py) limits the Ticket contract to event, seats and base price. The [driver](../main.py) passes either subtype to show_price. Both two-seat tickets print PKR 2,000 before any category discount.

Only RefundableTicket defines refund. The driver calls it once on the known refundable instance. The capability test verifies that the other ticket has no refund attribute without attempting a refund.
