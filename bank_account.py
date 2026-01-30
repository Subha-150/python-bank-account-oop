# bank_account.py
# This program simulates basic bank operations using OOP concepts in Python

# 2. Define base class with constructor
class BankAccount:
    def __init__(self, account_holder, balance=0):
        # 3. Attributes
        self.account_holder = account_holder
        self.__balance = balance  # 4. Encapsulation (private attribute)

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance.")

    # Method to check balance
    def get_balance(self):
        return self.__balance

    # Method to display account details
    def display_account(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: ₹{self.__balance}")


# 5. Inheritance: SavingsAccount inherits BankAccount
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance=0, interest_rate=0.03):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    # 6. Method overriding
    def display_account(self):
        super().display_account()
        print(f"Interest Rate: {self.interest_rate * 100}%")


# 8. Simulate real bank operations
def bank_operations():
    print("---- Bank Operations Simulation ----")

    # 7. Create multiple objects
    account1 = BankAccount("Alice", 5000)
    account2 = SavingsAccount("Bob", 10000)

    # Operations on first account
    print("\n--- Account 1 ---")
    account1.deposit(2000)
    account1.withdraw(1500)
    account1.display_account()

    # Operations on second account
    print("\n--- Account 2 (Savings Account) ---")
    account2.deposit(3000)
    account2.withdraw(5000)
    account2.display_account()


# Main execution
if __name__ == "__main__":
    bank_operations()
