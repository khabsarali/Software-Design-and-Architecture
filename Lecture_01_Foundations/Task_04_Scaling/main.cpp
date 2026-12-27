#include <iostream>
#include <set>
#include <string>

enum class Result { enrolled, duplicate, missingPrerequisite, full };

class EnrollmentPolicy {
public:
    Result check(bool alreadyEnrolled, bool eligible, bool hasSeat) const {
        if (alreadyEnrolled) return Result::duplicate;
        if (!eligible) return Result::missingPrerequisite;
        if (!hasSeat) return Result::full;
        return Result::enrolled;
    }
};

class Section {
    std::size_t capacity;
    std::set<std::string> roster;
    EnrollmentPolicy policy;

public:
    explicit Section(std::size_t seats) : capacity(seats) {}

    Result enroll(const std::string& student, bool passedPrerequisite) {
        const auto result = policy.check(roster.count(student) != 0,
                                         passedPrerequisite,
                                         roster.size() < capacity);
        if (result == Result::enrolled) roster.insert(student);
        return result;
    }

    std::size_t size() const { return roster.size(); }
};

int main() {
    Section section(1);
    int failures = 0;
    auto test = [&](const char* name, bool passed) {
        std::cout << (passed ? "PASS " : "FAIL ") << name << '\n';
        if (!passed) ++failures;
    };

    test("Prerequisite failure leaves the seat open",
         section.enroll("A", false) == Result::missingPrerequisite && section.size() == 0);
    test("Eligible student gets the last seat",
         section.enroll("B", true) == Result::enrolled && section.size() == 1);
    test("Repeat request reports duplicate even when full",
         section.enroll("B", true) == Result::duplicate && section.size() == 1);
    test("Another student cannot exceed capacity",
         section.enroll("C", true) == Result::full && section.size() == 1);
    Section closed(0);
    test("Zero capacity blocks enrollment",
         closed.enroll("D", true) == Result::full && closed.size() == 0);
    return failures == 0 ? 0 : 1;
}
