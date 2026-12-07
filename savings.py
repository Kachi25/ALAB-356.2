
# Import BankAccount from bank.py
from bank import BankAccount


# Child class
class SavingsAccount(BankAccount):

    def __init__(self, account_number, owner, balance=0, interest_rate=5):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    # Calculate and add interest
    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return self.balance

    # Override the parent __str__ method
    def __str__(self):
        return (
            f"Account {self.account_number} - "
            f"Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}, "
            f"Interest Rate: {self.interest_rate}%"
        )


# Test SavingsAccount
if __name__ == "__main__":

    savings = SavingsAccount("67890", "Bob", 1000, 5)

    print("Initial Savings Account:")
    print(savings)

    print("\nDepositing $500...")
    savings.deposit(500)
    print(savings)

    print("\nWithdrawing $200...")
    savings.withdraw(200)
    print(savings)

    print("\nApplying Interest...")
    savings.apply_interest()
    print(savings)
