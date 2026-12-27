class Product:
    def __init__(self, name="Unknown", price=0):
        self.name = name
        self.price = price

    def display(self):
        print("Product:", self.name)
        print("Price:", self.price)


name = input("Enter product name: ")
price = input("Enter product price: ")

if price == "":
    p1 = Product(name)
else:
    p1 = Product(name, float(price))

p1.display()
