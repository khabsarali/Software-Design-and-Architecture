#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Student { std::string studentId; };
struct Course {
    std::string courseCode;
    bool open;
    int seats;
};
enum class Status { Closed, Duplicate, Full, Confirmed };
struct Enrollment {
    std::string studentId;
    std::string courseCode;
    Status status;
};

class RegistrationService {
    std::vector<Enrollment> records;

public:
    Status enroll(const Student& student, Course& course) {
        if (!course.open) return Status::Closed;
        const bool duplicate = std::any_of(records.begin(), records.end(),
            [&](const Enrollment& entry) {
                return entry.studentId == student.studentId &&
                       entry.courseCode == course.courseCode &&
                       entry.status == Status::Confirmed;
            });
        if (duplicate) return Status::Duplicate;
        if (course.seats <= 0) return Status::Full;

        records.push_back({student.studentId, course.courseCode, Status::Confirmed});
        --course.seats;
        return Status::Confirmed;
    }

    std::size_t count() const { return records.size(); }
};

int main() {
    RegistrationService service;
    Course course{"SDA", false, 1};
    Student first{"S1"}, second{"S2"};
    auto check = [&](const Student& student, Status expected, int seats,
                     std::size_t saved) {
        const auto result = service.enroll(student, course);
        return result == expected && course.seats == seats && service.count() == saved;
    };

    if (!check(first, Status::Closed, 1, 0)) return 1;
    course.open = true;
    if (!check(first, Status::Confirmed, 0, 1)) return 2;
    if (!check(first, Status::Duplicate, 0, 1)) return 3;
    if (!check(second, Status::Full, 0, 1)) return 4;
    std::cout << "All 4 registration checks passed.\n";
}
