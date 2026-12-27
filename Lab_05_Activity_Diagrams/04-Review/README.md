# Part D · Review and reflection

## Design explanation

The activity diagram follows one attempt to place an order. The customer opens the store, selects one or more products and adds them to the cart. After reviewing the cart, the customer submits the order. The store then checks the requested quantity of every product.

The first decision asks whether the entire cart is available. Suppose a customer orders a notebook and two pens, but only one pen remains. The store displays “Item Out of Stock” and ends the attempt before requesting payment. When every item is available, the store calculates the total, asks the customer to confirm payment and processes the request.

The second decision uses the payment result. If payment fails, the store displays an error and ends the attempt without creating an order. If payment succeeds, the store records the order and shows the customer a confirmation containing the order number. Each of the three outcomes has its own activity final. Following any one path therefore shows exactly what the customer sees and whether the store creates an order.

## Three reflection points

1. A guard can express a rule for the entire cart. Testing a mixed cart helped clarify what “all” means.
2. Separate activity finals make it easy to check which paths can reach the order record. A join would wait for mutually exclusive outcomes.
3. How could the store handle stock changing between the availability check and payment? This model leaves that timing issue open.

## Review of the shopping model

| Check | Evidence |
| --- | --- |
| Action order | Cart review and submission precede the stock check. |
| Stock before payment | The unavailable route ends before the total is calculated. |
| Guard coverage | All available versus any unavailable, then payment success versus failure. |
| Complete paths | Three distinct final nodes follow the three customer messages. |
| No parallel join | Each alternative ends independently. |
| Readability | The PNG places the successful route vertically and both error routes to the right. |

The [existing peer review record](../README.md#peer-review-checklist) recommends separate endings for the two failures. The editable model has a separate final for each. This check verifies the diagram itself. A new student exchange has not been conducted.

## Reproduce the checks

Run `python verify.py` from this folder with Python 3. The script reads both editable files, compares their arrows and guards with the five expected paths, and reports any missing or unexpected transitions.
