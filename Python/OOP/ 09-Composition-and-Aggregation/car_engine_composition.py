class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def show_engine(self):
        print("Horsepower:", self.horsepower)


class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.engine = Engine(horsepower)

    def show_car(self):
        print("Car Brand:", self.brand)
        self.engine.show_engine()


brand = input("Enter car brand: ")
horsepower = int(input("Enter engine horsepower: "))

car = Car(brand, horsepower)
car.show_car()
