class Cash:
    def pay(self, amount):
        print("Paid ₹", amount, "using Cash")


class UPI:
    def pay(self, amount):
        print("Paid ₹", amount, "using UPI")


class Card:
    def pay(self, amount):
        print("Paid ₹", amount, "using Card")


amount = float(input("Enter payment amount: "))
choice = input("Choose payment method (cash/upi/card): ").lower()

if choice == "cash":
    payment = Cash()
elif choice == "upi":
    payment = UPI()
elif choice == "card":
    payment = Card()
else:
    print("Invalid payment method")
    exit()

payment.pay(amount)
