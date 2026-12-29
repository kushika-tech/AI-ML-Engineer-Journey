class Dog:
    def speak(self):
        print("Dog says Woof!")


class Cat:
    def speak(self):
        print("Cat says Meow!")


class Person:
    def speak(self):
        print("Person is speaking")


def make_sound(obj):
    obj.speak()


choice = input("Choose dog, cat, or person: ").lower()

if choice == "dog":
    obj = Dog()
elif choice == "cat":
    obj = Cat()
elif choice == "person":
    obj = Person()
else:
    print("Invalid choice")
    exit()

make_sound(obj)
