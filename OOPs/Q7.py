# Create a class named BankAccount.

# Requirements:
# 1. Create a constructor with account_holder and balance.
# 2. Create a method named deposit(amount) that adds money to the balance.
# 3. Create a method named display_balance() that prints the account holder and current balance.
# 4. Create one object and deposit some amount.
# 5. Display the updated balance.

class BankAccount():


    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self,amount):
        self.amount = amount
        self.balance + self.amount
        self.balance = self.balance + amount

    def display_balance(self):
        print(self.account_holder)
        print(self.balance)

n = BankAccount("nitin",50000)
n.deposit(2000)
n.display_balance()
print(n.account_holder,n.balance)

