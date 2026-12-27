class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)


name = input("Enter account holder name: ")
balance = float(input("Enter balance: "))

account = BankAccount(name, balance)
account.display()
