
class BankAccount:
    def __init__(self, account_number, account_holder, balance = 0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposit added...")
    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient balance. Current balance: {self.balance}")
        self.balance -= amount
        print('Money withdrawn...')

class Bank(BankAccount):
    def add_account(self):
        print("Account added...")
    def remove_account(self):
        print("Account removed...")
    def get_total_assets(self):
        print(sum(self.balance))