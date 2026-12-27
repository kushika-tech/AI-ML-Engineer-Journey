class Mobile:
    def __init__(self, brand, model, storage, price):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.price = price

    def display(self):
        print("\nMobile Details")
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Storage:", self.storage, "GB")
        print("Price:", self.price)


brand = input("Enter mobile brand: ")
model = input("Enter mobile model: ")
storage = int(input("Enter storage in GB: "))
price = float(input("Enter mobile price: "))

m1 = Mobile(brand, model, storage, price)
m1.display()
