# Custom exception for insufficient funds
class InsufficientFundsError(Exception):
    pass

# Base class, initialization for a bank account
class BankAccount:

    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    # Add money to the account
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount
        return self.balance

    # Withdraw money from the account
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds.")

        self.balance -= amount
        return self.balance

    # Display account information
    def __str__(self):
        return (
            f"Account {self.account_number} - "
            f"Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}"
        )


# Test BankAccount
if __name__ == "__main__":

    account = BankAccount("12345", "Alice", 500)

    print("Initial Account:")
    print(account)

    print("\nDepositing $200...")
    account.deposit(200)
    print(account)

    print("\nWithdrawing $100...")
    account.withdraw(100)
    print(account)

    print("\nAttempting to withdraw $1000...")

    try:
        account.withdraw(1000)
    except InsufficientFundsError as error:
        print(f"Error: {error}")
