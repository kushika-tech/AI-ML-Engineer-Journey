class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display(self):
        print("\nCar Details")
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)


brand = input("Enter car brand: ")
model = input("Enter car model: ")
price = float(input("Enter car price: "))

c1 = Car(brand, model, price)
c1.display()
