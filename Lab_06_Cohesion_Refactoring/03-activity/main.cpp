#include "../02-classes/hostel.hpp"
#include <cassert>
#include <iostream>

int main() {
    StudentServices student("Demo Student", "SE-01");
    student.assignRoomToStudent("B12");
    assert(student.issueGymMembershipCard() == "Demo Student / SE-01 / B12");

    MessManagement kitchen("Vegetable omelette", 1.5);
    const auto breakfast = kitchen.cookDailyBreakfast(20, 0.1);
    assert(breakfast == "Vegetable omelette for 20 using 2.000000 kg");
    assert(kitchen.remainingKg() == 0);
    std::cout << "Serving " << breakfast << '\n';

    MessManagement stocked("Potatoes", 3);
    stocked.cookDailyBreakfast(4, 0.25);
    assert(stocked.remainingKg() == 2);
    try {
        stocked.cookDailyBreakfast(-1, 0.1);
        assert(false);
    } catch (const std::invalid_argument&) {
        assert(stocked.remainingKg() == 2);
    }

    FinanceAndBilling ledger(30, 1500, 50000);
    assert(ledger.generateElectricityBill(20) == 600);
    assert(ledger.calculateWardenSalary(2) == 100000);
    assert(ledger.printStudentFeeReceipt("SE-01") == "SE-01 paid PKR 1500");

    FacilityMaintenance network;
    assert(!network.isOnline());
    network.repairBrokenWiFiRouter();
    assert(network.isOnline());
    std::cout << "All checks passed.\n";
}
