from dataclasses import dataclass

from task_b_srp.registration import PRICE_PER_SEAT


@dataclass(frozen=True)
class Ticket:
    event: str
    seats: int

    def price(self) -> int:
        return self.seats * PRICE_PER_SEAT


class RefundableTicket(Ticket):
    def refund(self) -> None:
        print("Refund processed")


class NonRefundableTicket(Ticket):
    """Standard ticket with only the shared pricing capability."""
