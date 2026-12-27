#include <cassert>
#include <iostream>
#include <string>

struct Expense {
    std::string expenseId, description;
    long long amount;
    std::string expenseDate, category;
    bool hasReceipt;
};

class ExpenseApprovalValidator {
    static bool blank(const std::string& s) {
        return s.find_first_not_of(" \t\r\n") == std::string::npos;
    }
public:
    // An empty message means the claim can proceed to review.
    static std::string validateSubmission(const Expense& e, bool receiptRequired) {
        if (e.amount <= 0) return "Enter a positive amount";
        if (blank(e.description)) return "Describe the expense";
        if (blank(e.category)) return "Select a category";
        if (receiptRequired && !e.hasReceipt) return "Attach a receipt";
        return {};
    }
};

int main() {
    Expense claim{"E1", "Bus to client office", 25000, "2026-10-20", "Travel", false};
    auto validate = ExpenseApprovalValidator::validateSubmission;
    assert(validate(claim, false).empty());
    assert(validate(claim, true) == "Attach a receipt");
    claim.hasReceipt = true;
    assert(validate(claim, true).empty());
    claim.amount = 0;
    assert(validate(claim, true) == "Enter a positive amount");
    claim.amount = -1;
    assert(validate(claim, true) == "Enter a positive amount");
    claim.amount = 25000;
    claim.description = "  ";
    assert(validate(claim, true) == "Describe the expense");
    claim.description = "Bus to client office";
    claim.category.clear();
    assert(validate(claim, true) == "Select a category");
    std::cout << "Expense checks passed\n";
}
