from dataclasses import dataclass

from task_b_srp.registration import FeePolicy, Registration, RegistrationRepository
from task_c_ocp.payments import PaymentMethod
from task_e_isp.notifications import Notifier


@dataclass
class RegistrationService:
    fees: FeePolicy
    payment: PaymentMethod
    repository: RegistrationRepository
    notifier: Notifier

    def register(self, registration: Registration, category: str) -> bool:
        amount = self.fees.calculate(registration.seats, category)
        if not self.payment.process_payment(amount):
            return False
        self.repository.save(registration)
        self.notifier.send("Registration confirmed")
        return True
