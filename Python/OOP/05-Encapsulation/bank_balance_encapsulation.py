class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def get_balance(self):
        return self.__balance


balance = float(input("Enter initial balance: "))

account = BankAccount(balance)

amount = float(input("Enter deposit amount: "))
account.deposit(amount)

amount = float(input("Enter withdrawal amount: "))
account.withdraw(amount)

print("Final Balance:", account.get_balance())
