from typing import Protocol


class PaymentMethod(Protocol):
    def process_payment(self, amount: int) -> bool:
        """Return True only when payment succeeds."""
        ...


class CardPayment:
    def process_payment(self, amount: int) -> bool:
        print("Card payment:", amount)
        return True


class CashPayment:
    def process_payment(self, amount: int) -> bool:
        print("Cash payment:", amount)
        return True


class WalletPayment:
    def process_payment(self, amount: int) -> bool:
        print("Wallet payment:", amount)
        return True
