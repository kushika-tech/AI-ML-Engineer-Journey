class Bank:
    interest_rate = 0

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def calculate_interest(self):
        return self.balance * Bank.interest_rate / 100

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)
        print("Interest:", self.calculate_interest())


Bank.interest_rate = float(input("Enter interest rate: "))

name = input("Enter account holder name: ")
balance = float(input("Enter balance: "))

account = Bank(name, balance)
account.display()
