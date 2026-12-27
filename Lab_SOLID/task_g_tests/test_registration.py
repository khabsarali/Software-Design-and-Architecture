import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock

from main import main
from task_b_srp.registration import FeeCalculator, InMemoryRepository, Registration
from task_d_lsp.tickets import NonRefundableTicket, RefundableTicket
from task_e_isp.notifications import ConsoleNotifier, EmailNotifier
from task_f_dip.service import RegistrationService


class RegistrationTests(unittest.TestCase):
    def setUp(self):
        self.entry = Registration("Ayesha", "Tech Symposium", 2)

    def test_fees(self):
        fees = FeeCalculator()
        self.assertEqual(fees.calculate(2, "student"), 1600)
        self.assertEqual(fees.calculate(2, "regular"), 2000)

    def test_demo_order_and_substitution(self):
        output = StringIO()
        with redirect_stdout(output):
            main()
        self.assertEqual(output.getvalue().splitlines(), [
            "Card payment: 1600",
            "Saving registration: Ayesha Tech Symposium",
            "EMAIL: Registration confirmed",
            "Cash payment: 2000",
            "Saving registration: Ali Career Fair",
            "CONSOLE: Registration confirmed",
            "Wallet payment: 800",
            "Saving registration: Sara Design Workshop",
            "CONSOLE: Registration confirmed",
            "Saved registrations: 3",
            "Tech Symposium base price (PKR): 2000",
            "Career Fair base price (PKR): 2000",
            "Refund processed",
        ])

    def test_repository_keeps_all_fields(self):
        repository = InMemoryRepository()
        with redirect_stdout(StringIO()):
            repository.save(self.entry)
        self.assertEqual(repository.records, [Registration("Ayesha", "Tech Symposium", 2)])

    def test_decline_stops_workflow(self):
        payment, repository, notifier = Mock(), Mock(), Mock()
        payment.process_payment.return_value = False
        service = RegistrationService(FeeCalculator(), payment, repository, notifier)
        self.assertFalse(service.register(self.entry, "student"))
        payment.process_payment.assert_called_once_with(1600)
        repository.save.assert_not_called()
        notifier.send.assert_not_called()

    def test_ticket_capabilities(self):
        fixed = NonRefundableTicket("Fair", 2)
        flexible = RefundableTicket("Fair", 2)
        self.assertEqual(fixed.price(), flexible.price())
        self.assertFalse(hasattr(fixed, "refund"))
        self.assertTrue(callable(flexible.refund))

    def test_focused_channels(self):
        for channel in (EmailNotifier(), ConsoleNotifier()):
            self.assertTrue(callable(channel.send))
            self.assertFalse(hasattr(channel, "send_sms"))

    def test_invalid_seats(self):
        with self.assertRaises(ValueError):
            Registration("Ali", "Fair", 0)
