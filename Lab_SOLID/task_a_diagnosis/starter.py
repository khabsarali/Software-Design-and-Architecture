class Ticket:
    def __init__(self, event, seats):
        self.event = event
        self.seats = seats

    def price(self):
        return self.seats * 1000

    def refund(self):
        print("Refund processed")


class NonRefundableTicket(Ticket):
    def refund(self):
        raise Exception("This ticket cannot be refunded")


class SmartNotifier:
    def send_email(self, message):
        pass

    def send_sms(self, message):
        pass

    def send_console(self, message):
        pass


class EmailNotifier(SmartNotifier):
    def send_email(self, message):
        print("EMAIL:", message)

    def send_sms(self, message):
        raise NotImplementedError

    def send_console(self, message):
        raise NotImplementedError


class RegistrationManager:
    def __init__(self):
        self.notifier = EmailNotifier()

    def register(self, student, event, seats, category, payment):
        if category == "student":
            amount = seats * 1000 * 0.8
        else:
            amount = seats * 1000

        if payment == "card":
            print("Card payment:", amount)
        elif payment == "cash":
            print("Cash payment:", amount)

        print("Saving registration:", student, event)
        self.notifier.send_email("Registration confirmed")


manager = RegistrationManager()
manager.register("Ayesha", "Tech Symposium", 2, "student", "card")
