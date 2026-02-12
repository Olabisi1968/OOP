
class BankAccount:
    def __init__(self,account_number,owner_name,balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
    def deposite(self,amount):
        self.balance = self.balance+amount
        print(f"deposite successfully , new balance : {self.balance}")
    def withdraw(self,amount):
        if(amount> self.balance):
            print("insufficent fund")
            return
        self.balance = self.balance - amount
        print(f"withdraw successfully , new balance : {self.balance}")
    def showbalance(self):
        print(f"current balance in account {self.account_number} is {self.balance}")
acc = BankAccount(1025,'Ron',1000)
acc.showbalance()
acc.deposite(1000)
acc.withdraw(2500)
acc.withdraw(500)
 