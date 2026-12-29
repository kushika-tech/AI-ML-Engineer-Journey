from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


choice = input("Enter animal (dog/cat): ").lower()

if choice == "dog":
    animal = Dog()
elif choice == "cat":
    animal = Cat()
else:
    print("Invalid choice")
    exit()

animal.sound()
