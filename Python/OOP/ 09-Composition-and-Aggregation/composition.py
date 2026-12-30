class Engine:
    def __init__(self, engine_type):
        self.engine_type = engine_type

    def display(self):
        print("Engine Type:", self.engine_type)


class Car:
    def __init__(self, engine_type):
        self.engine = Engine(engine_type)

    def display_car(self):
        print("Car Details")
        self.engine.display()


engine_type = input("Enter engine type: ")

car = Car(engine_type)
car.display_car()
