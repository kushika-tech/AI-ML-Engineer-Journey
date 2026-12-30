class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def display(self):
        print("Customer:", self.name)
        print("Phone:", self.phone)


class Order:
    def __init__(self, order_id, customer, amount):
        self.order_id = order_id
        self.customer = customer
        self.amount = amount

    def display(self):
        print("Order ID:", self.order_id)
        self.customer.display()
        print("Order Amount:", self.amount)


name = input("Enter customer name: ")
phone = input("Enter phone number: ")

order_id = input("Enter order ID: ")
amount = float(input("Enter order amount: "))

customer = Customer(name, phone)
order = Order(order_id, customer, amount)

order.display()
