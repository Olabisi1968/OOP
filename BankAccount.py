# A Bank Account Data Definition: A bank account has an account_number, 
# an owner_name, and a balance. Class Implementation: 
# The BankAccount class would have an __init__ method that takes account_number 
# and owner_name as arguments and initializes the balance to 0. 
# It would also have methods like deposit(amount) and withdraw(amount) to modify the balance. 
# This structure provides a clear, self-contained unit that represents a bank account.

class BankAccount:
    def __init__(self, account_number, owner_name):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

account = BankAccount("0002480090", "Olabisi")
account.deposit(5000)
account.withdraw(450)
print(account.balance) 
print(f"account balance is{account.balance}")
