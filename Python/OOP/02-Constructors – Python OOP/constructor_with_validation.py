class BankAccount:
    def __init__(self, name, balance):
        self.name = name

        if balance >= 0:
            self.balance = balance
        else:
            self.balance = 0
            print("Invalid balance. Setting balance to 0.")

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


name = input("Enter account holder name: ")
balance = float(input("Enter initial balance: "))

account = BankAccount(name, balance)
account.display()
