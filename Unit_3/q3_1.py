# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 3, Q3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, number, name, balance=0):
        self._number = number      # protected
        self.name = name
        self.__balance = balance   # private
        self.history = [f"Opened with {balance}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount
        self.history.append(f"Deposit {amount}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            raise ValueError("Invalid amount or insufficient balance")
        self.__balance -= amount
        self.history.append(f"Withdraw {amount}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to same account")
        self.withdraw(amount)
        other.deposit(amount)

    @classmethod
    def set_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def valid_number(number):
        return number.isdigit() and len(number) == 6

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Details 6.Set rate 7.Exit")
    ch = input("Choice: ")
    try:
        if ch == "7":
            break
        elif ch == "1":
            no = input("6-digit account no: ")
            if not BankAccount.valid_number(no) or no in accounts:
                print("Invalid or duplicate number")
                continue
            accounts[no] = BankAccount(no, input("Name: "))
            print("Total accounts:", BankAccount.total_accounts)
        elif ch in ("2", "3", "4", "5"):
            acc = accounts[input("Account no: ")]
            if ch == "2":
                acc.deposit(float(input("Amount: ")))
            elif ch == "3":
                acc.withdraw(float(input("Amount: ")))
            elif ch == "4":
                other = accounts[input("To account: ")]
                acc.transfer(other, float(input("Amount: ")))
            print(acc.name, "| Balance:", acc.balance, "| Rate:", BankAccount.interest_rate)
            if ch == "5":
                print(acc.history)
        elif ch == "6":
            BankAccount.set_rate(float(input("New rate: ")))
    except KeyError:
        print("Account not found")
    except ValueError as e:
        print(e)
