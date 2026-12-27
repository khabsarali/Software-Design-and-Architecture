#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Order {
    int id;
    int totalCents;
    std::string email;
};

struct OrderValidator {
    void validate(const Order& order) const {
        if (order.id <= 0 || order.totalCents <= 0 || order.email.empty()) {
            throw std::invalid_argument("Invalid order");
        }
    }
};

struct InvoiceFormatter {
    std::string format(const Order& order) const {
        return "Invoice #" + std::to_string(order.id) + " - " +
               std::to_string(order.totalCents) + " cents";
    }
};

struct Message {
    std::string recipient;
    std::string body;
};

struct ConfirmationMailer {
    std::vector<Message> outbox;

    void send(const std::string& recipient, const std::string& invoice) {
        outbox.push_back({recipient, "Order confirmed. " + invoice});
    }
};

struct AuditLog {
    std::vector<int> confirmedOrders;

    void recordConfirmation(int orderId) {
        confirmedOrders.push_back(orderId);
    }
};

struct OrderService {
    OrderValidator validator;
    InvoiceFormatter formatter;
    ConfirmationMailer& mailer;
    AuditLog& audit;

    void confirm(const Order& order) {
        validator.validate(order);
        const auto invoice = formatter.format(order);
        mailer.send(order.email, invoice);
        audit.recordConfirmation(order.id);
    }
};

int main() {
    ConfirmationMailer mailer;
    AuditLog audit;
    OrderService service{{}, {}, mailer, audit};
    service.confirm({42, 1250, "buyer@example.com"});

    if (mailer.outbox.size() != 1 ||
        mailer.outbox.front().recipient != "buyer@example.com" ||
        mailer.outbox.front().body != "Order confirmed. Invoice #42 - 1250 cents" ||
        audit.confirmedOrders != std::vector<int>{42}) {
        std::cerr << "Unexpected confirmation or audit entry\n";
        return 1;
    }
    std::cout << mailer.outbox.front().body << '\n';

    const Order invalidOrders[] = {
        {0, 1250, "buyer@example.com"},
        {43, 0, "buyer@example.com"},
        {44, -1, "buyer@example.com"},
        {45, 1250, ""}
    };
    for (const auto& order : invalidOrders) {
        try {
            service.confirm(order);
            std::cerr << "Accepted an invalid order\n";
            return 1;
        } catch (const std::invalid_argument&) {
            if (mailer.outbox.size() != 1 || audit.confirmedOrders.size() != 1) {
                std::cerr << "Invalid order caused a side effect\n";
                return 1;
            }
        }
    }
    std::cout << "Passed 1 valid and 4 invalid order checks.\n";
}
