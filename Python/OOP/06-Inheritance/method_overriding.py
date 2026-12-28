class Animal:
    def sound(self):
        print("Animal makes a sound")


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
    animal = None

if animal:
    animal.sound()
else:
    print("Invalid choice")
