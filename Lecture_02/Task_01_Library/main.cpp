#include <algorithm>
#include <cassert>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>

class Membership {
    std::string memberId;
    int startDay, endDay;
public:
    Membership(std::string id, int start, int end)
        : memberId(id), startDay(start), endDay(end) {}
    bool isActive(int day) const { return startDay <= day && day <= endDay; }
    std::string holder() const { return memberId; }
};

class BookCopy {
    friend class Loan;
    std::string barcode, bookId;
    bool onLoan = false;
    void checkOut() {
        if (onLoan) throw std::logic_error("Already on loan");
        onLoan = true;
    }
    void checkIn() { onLoan = false; }
public:
    BookCopy(std::string code, std::string book) : barcode(code), bookId(book) {}
    BookCopy(const BookCopy&) = delete;
    BookCopy& operator=(const BookCopy&) = delete;
    bool isAvailable() const { return !onLoan; }
};

class Loan {
    friend class CheckoutController;
    std::string memberId;
    BookCopy& copy;
    int startDay, dueDay;
    std::optional<int> returnedDay;
    Loan(std::string id, BookCopy& item, int day)
        : memberId(id), copy(item), startDay(day), dueDay(day + 14) {
        copy.checkOut();
    }
public:
    Loan(const Loan&) = delete;
    void returnOn(int day) {
        if (returnedDay || day < startDay) throw std::logic_error("Invalid return");
        returnedDay = day;
        copy.checkIn();
    }
    int overdueDays(int day) const {
        return std::max(0, returnedDay.value_or(day) - dueDay);
    }
};

struct CheckoutController {
    static Loan borrow(const Membership& m, BookCopy& item, int day) {
        if (!m.isActive(day)) throw std::logic_error("Inactive membership");
        return Loan(m.holder(), item, day);
    }
};

int main() {
    Membership m1("M1", 1, 60), m2("M2", 1, 60), expired("M3", 1, 4);
    BookCopy first("C1", "B1"), second("C2", "B1");
    auto rejected = [&](const Membership& m) {
        try { CheckoutController::borrow(m, first, 5); }
        catch (const std::logic_error&) { return true; }
        return false;
    };
    assert(rejected(expired) && first.isAvailable());
    auto loan = CheckoutController::borrow(m1, first, 5);
    assert(rejected(m2) && !first.isAvailable() && second.isAvailable());
    assert(loan.overdueDays(19) == 0);
    loan.returnOn(22);
    assert(loan.overdueDays(30) == 3 && first.isAvailable());
    auto next = CheckoutController::borrow(m2, first, 23);
    next.returnOn(24);
    std::cout << "Library checks passed\n";
}
