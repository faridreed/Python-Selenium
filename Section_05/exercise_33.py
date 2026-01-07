
class BankAccount:
    def __init__(self, acc_number, balance):
        self.acc_number = acc_number
        self.balance = balance


    def deposit(self, amount):
        if amount < 1:
            print("Invalid deposit amount...")
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def print_balance(self):
        print(f"Available balance: {self.balance}")


acc1 = BankAccount(1,1000)
acc1.deposit(2000)
acc1.withdraw(500)
acc1.print_balance()

acc2 = BankAccount(2, 2000)
acc2.deposit(1000)
acc2.withdraw(1000)
acc2.print_balance()