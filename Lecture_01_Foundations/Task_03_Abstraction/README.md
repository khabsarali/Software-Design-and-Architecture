# What should a payment service hide?

*PDF pages 19–21 · Abstraction and information hiding*

A registration screen needs to know whether a fee was authorized, captured or refunded. A payment service can expose those operations while keeping provider-specific code in an adapter.

| Operation | What the caller supplies | What the caller receives |
|---|---|---|
| authorize | Amount, currency and payment token | Authorization reference or decline reason |
| capture | Authorization reference and amount | Receipt reference or payment status |
| refund | Receipt reference and amount | Refund reference or failure reason |

Hide the gateway endpoint, credentials, SDK calls, response parsing and database tables. Keep the business consequences visible. For example, a timeout after capture can mean the payment went through. Return a pending status and a tracking reference so the screen can show “Checking payment” while the service reconciles the result.

A useful test is to replace the gateway adapter with a fake that returns pending, then verify the screen neither marks the fee paid nor initiates a second charge.
