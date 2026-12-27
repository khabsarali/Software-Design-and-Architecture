# Task C — Open/closed principle

[payments.py](payments.py) defines one operation, `process_payment(amount)`. CardPayment, CashPayment and WalletPayment accept whole rupees and return a success flag.

WalletPayment is the extension example. The [driver](../main.py) passes it to the same service used for card and cash. The workflow checks success without inspecting the provider. Run `python main.py` from the lab directory and look for the PKR 800 wallet payment.
