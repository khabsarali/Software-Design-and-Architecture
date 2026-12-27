from task_b_srp.registration import FeeCalculator, InMemoryRepository, Registration
from task_c_ocp.payments import CardPayment, CashPayment, WalletPayment
from task_d_lsp.tickets import NonRefundableTicket, RefundableTicket, Ticket
from task_e_isp.notifications import ConsoleNotifier, EmailNotifier
from task_f_dip.service import RegistrationService


def show_price(ticket: Ticket) -> None:
    print(ticket.event, "base price (PKR):", ticket.price())


def main() -> None:
    fees = FeeCalculator()
    repository = InMemoryRepository()
    card = RegistrationService(fees, CardPayment(), repository, EmailNotifier())
    cash = RegistrationService(fees, CashPayment(), repository, ConsoleNotifier())
    wallet = RegistrationService(fees, WalletPayment(), repository, ConsoleNotifier())

    card.register(Registration("Ayesha", "Tech Symposium", 2), "student")
    cash.register(Registration("Ali", "Career Fair", 2), "regular")
    wallet.register(Registration("Sara", "Design Workshop", 1), "student")
    print("Saved registrations:", len(repository.records))

    refundable = RefundableTicket("Tech Symposium", 2)
    fixed = NonRefundableTicket("Career Fair", 2)
    show_price(refundable)
    show_price(fixed)
    refundable.refund()


if __name__ == "__main__":
    main()
