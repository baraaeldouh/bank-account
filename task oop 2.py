class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn {amount}")
        else:
            print("Insufficient balance")

    def show_balance(self):
        print(f"Current balance: {self.balance}")


account1 = BankAccount("Baraa", 1000)

account1.show_balance()
account1.deposit(500)
account1.withdraw(300)
account1.show_balance()