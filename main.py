import csv
import os
from datetime import date

FIELDS = ['date', 'withdraw', 'deposit', 'total']

MENU = """Personal Budget Tracker
Enter the operation:
1) Deposit
2) Withdraw
3) Check balance
4) Print monthly summary
5) Exit
> """

class BudgetTracker:
    def __init__(self, file_name=None):
        self.file_name = file_name or date.today().strftime("%Y-%m-budget.csv")
        if os.path.getsize(self.file_name) == 0 or not os.path.exists(self.file_name):
            with open(self.file_name, 'w', buffering=1) as file:
                csv.DictWriter(file, fieldnames=FIELDS).writeheader()
        rows = self._rows()
        self.total = rows[-1]["total"] if rows else 0


    def _rows(self):
        with open(self.file_name, 'r', newline="") as file:
            return list(csv.DictReader(file))


    def deposit(self, amount):
        if amount > 0:
            self.total += amount
            self.writer.writerow({"date": date.today(), "withdraw": 0, "deposit": amount, "total": self.total})
        else:
            print("Deposits have to be $1 minimum")


    def withdraw(self, amount):
        if amount <= self.total and amount > 0:
            self.total -= amount
            self.writer.writerow({"date": date.today(), "withdraw": amount, "deposit": 0, "total": self.total})
        else:
            print(f"Maximum ${self.total} withdraw or needs to be above $1")


    def get_total(self):
        reader = csv.DictReader(open(self.file_name, 'r'))
        if os.path.getsize(self.file_name) > 30:
            for row in reader:
                temp = row["total"]
            return int(temp)
        return 0


    def summary(self):
        reader = csv.DictReader(open(self.file_name, 'r'))
        withdraw = deposit = w_count = d_count = 0
        for row in reader:
            if int(row["deposit"]) == 0:
                withdraw += int(row["withdraw"])
                w_count += 1
            else:
                deposit += int(row["deposit"])
                d_count += 1
        print("SUMMARY")
        print("----------------------------------")
        print(f"Amount of deposits: {d_count}")
        print(f"Total deposit amount: ${deposit}")
        print("----------------------------------")
        print(f"Amount of withdraws: {w_count}")
        print(f"Total withdraw amount: ${withdraw}")
        print("----------------------------------")
        print(f"Total account balance: ${self.total}")


    @property
    def total(self):
        return self._total


    @total.setter
    def total(self, amount):
        self._total = amount


tracker = BudgetTracker()


def main():
    while True:
        try:
            choice = int(input(MENU))
            if choice == 1 or choice == 2:
                amount = int(input("Enter amount: "))
        except ValueError:
            print("Invalid option.. Try again.")
            continue
        match choice:
            case 1:
                tracker.deposit(amount)
            case 2:
                tracker.withdraw(amount)
            case 3:
                print(f"Your balance is ${tracker.total}")
            case 4:
                tracker.summary()
            case 5:
                break
            case _:
                continue


if __name__ == "__main__":
    main()