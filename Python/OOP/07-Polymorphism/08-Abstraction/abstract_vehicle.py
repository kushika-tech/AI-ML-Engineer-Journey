from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")


choice = input("Choose vehicle (car/bike): ").lower()

if choice == "car":
    vehicle = Car()
elif choice == "bike":
    vehicle = Bike()
else:
    print("Invalid vehicle")
    exit()

vehicle.start()
vehicle.stop()
