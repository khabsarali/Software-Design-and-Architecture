# Part C · Online shopping and order placement

[Editable Draw.io model](../Lab05_Online_Shopping_2025-SE-31.drawio) · [PNG export](../Lab05_Online_Shopping_2025-SE-31.png)

## Plan the successful order

<u>Open</u> the store → <u>select</u> products → <u>add</u> them to the cart → <u>review</u> the cart → <u>submit</u> the order → <u>check</u> stock → <u>calculate</u> the amount → <u>request</u> payment confirmation → <u>process</u> payment → <u>record</u> the order → <u>show</u> the order number.

| Decision | Continue when | Stop when |
| --- | --- | --- |
| `All items in stock?` | [All items in stock] leads to the payable amount. | [One or more items unavailable] leads to “Item Out of Stock” and an activity final. |
| `Payment successful?` | [Payment succeeds] leads to the order record, confirmation number and final. | [Payment failed] leads to an error and a final without creating an order. |

The PNG abbreviates the first failure guard to “[Items unavailable]”. One unavailable product is enough to take that route.

![Online shopping with three separate endings](../Lab05_Online_Shopping_2025-SE-31.png)

## Test cases

| Cart | Payment result | Expected observation |
| --- | --- | --- |
| Book and pen both available | Approved | One recorded order and a confirmation showing its number |
| Book available, pen unavailable | Never requested | “Item Out of Stock” with no payment or order |
| Book and pen both available | Declined | Payment failure with no order or confirmation |

[Next · Review and explanation](../04-Review/)
