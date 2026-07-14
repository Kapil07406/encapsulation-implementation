# Encapsulation Example

class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   # Private Variable

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Balance:", self.__balance)

account = BankAccount("Kapil", 5000)

account.show_balance()

account.deposit(2000)
account.show_balance()

account.withdraw(3000)
account.show_balance()