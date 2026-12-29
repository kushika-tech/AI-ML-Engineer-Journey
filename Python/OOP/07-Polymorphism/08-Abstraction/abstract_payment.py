from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass


class UPI(Payment):
    def make_payment(self, amount):
        print("UPI payment successful:", amount)


class CreditCard(Payment):
    def make_payment(self, amount):
        print("Credit card payment successful:", amount)


class Cash(Payment):
    def make_payment(self, amount):
        print("Cash payment successful:", amount)


amount = float(input("Enter payment amount: "))
choice = input("Choose payment method (upi/card/cash): ").lower()

if amount <= 0:
    print("Enter a valid amount")
    exit()

if choice == "upi":
    payment = UPI()
elif choice == "card":
    payment = CreditCard()
elif choice == "cash":
    payment = Cash()
else:
    print("Invalid payment method")
    exit()

payment.make_payment(amount)
