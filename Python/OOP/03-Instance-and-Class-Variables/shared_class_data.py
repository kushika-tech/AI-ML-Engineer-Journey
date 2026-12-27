class ShoppingCart:
    tax_rate = 5

    def __init__(self, customer, amount):
        self.customer = customer
        self.amount = amount

    def calculate_total(self):
        tax = self.amount * ShoppingCart.tax_rate / 100
        return self.amount + tax

    def display(self):
        print("Customer:", self.customer)
        print("Amount:", self.amount)
        print("Tax Rate:", ShoppingCart.tax_rate, "%")
        print("Total:", self.calculate_total())


ShoppingCart.tax_rate = float(input("Enter tax percentage: "))

name = input("Enter customer name: ")
amount = float(input("Enter shopping amount: "))

cart = ShoppingCart(name, amount)
cart.display()
