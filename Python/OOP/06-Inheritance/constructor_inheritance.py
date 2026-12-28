class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def display_vehicle(self):
        print("Brand:", self.brand)


class Car(Vehicle):
    def __init__(self, brand, model, price):
        super().__init__(brand)
        self.model = model
        self.price = price

    def display(self):
        self.display_vehicle()
        print("Model:", self.model)
        print("Price:", self.price)


brand = input("Enter car brand: ")
model = input("Enter car model: ")
price = float(input("Enter car price: "))

c1 = Car(brand, model, price)
c1.display()
