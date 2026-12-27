#pragma once
#include <stdexcept>
#include <string>
#include <utility>

class StudentServices {
    std::string studentName, studentRollNo, roomNumber;
public:
    StudentServices(std::string name, std::string roll)
        : studentName(std::move(name)), studentRollNo(std::move(roll)) {}

    void assignRoomToStudent(std::string room) {
        if (room.empty()) throw std::invalid_argument("Missing room");
        roomNumber = std::move(room);
    }

    std::string issueGymMembershipCard() const {
        if (roomNumber.empty()) throw std::logic_error("Assign a room first");
        return studentName + " / " + studentRollNo + " / " + roomNumber;
    }
};

class MessManagement {
    std::string breakfastMenu;
    double vegetableStockKg;
public:
    MessManagement(std::string menu, double stock)
        : breakfastMenu(std::move(menu)), vegetableStockKg(stock) {
        if (stock < 0) throw std::invalid_argument("Negative stock");
    }

    double orderVegetablesFromMarket(double requiredKg) {
        if (requiredKg < 0) throw std::invalid_argument("Negative demand");
        // The example assumes immediate delivery.
        if (requiredKg > vegetableStockKg) vegetableStockKg = requiredKg;
        vegetableStockKg -= requiredKg;
        return requiredKg;
    }

    std::string cookDailyBreakfast(int portions, double kgPerPortion) {
        if (portions <= 0 || kgPerPortion < 0)
            throw std::invalid_argument("Invalid meal plan");
        const double requiredKg = portions * kgPerPortion;
        const double reservedKg = orderVegetablesFromMarket(requiredKg);
        return breakfastMenu + " for " + std::to_string(portions)
             + " using " + std::to_string(reservedKg) + " kg";
    }

    double remainingKg() const { return vegetableStockKg; }
};

class FinanceAndBilling {
    int electricityUnitsUsed, feeAmountPaid, wardenMonthlyPay;
public:
    FinanceAndBilling(int units, int paid, int pay)
        : electricityUnitsUsed(units), feeAmountPaid(paid), wardenMonthlyPay(pay) {
        if (units < 0 || paid < 0 || pay < 0)
            throw std::invalid_argument("Negative ledger entry");
    }

    long long generateElectricityBill(int rate) const {
        if (rate < 0) throw std::invalid_argument("Negative rate");
        return 1LL * electricityUnitsUsed * rate;
    }

    long long calculateWardenSalary(int months = 1) const {
        if (months < 0) throw std::invalid_argument("Negative period");
        return 1LL * wardenMonthlyPay * months;
    }

    std::string printStudentFeeReceipt(const std::string& roll) const {
        return roll + " paid PKR " + std::to_string(feeAmountPaid);
    }
};

class FacilityMaintenance {
    std::string wifiRouterStatus = "offline";
public:
    void repairBrokenWiFiRouter() { wifiRouterStatus = "online"; }
    bool isOnline() const { return wifiRouterStatus == "online"; }
};
