class Animal:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Animal:", self.name)


class Dog(Animal):
    def sound(self):
        print(self.name, "barks")


class Cat(Animal):
    def sound(self):
        print(self.name, "meows")


dog_name = input("Enter dog name: ")
cat_name = input("Enter cat name: ")

d1 = Dog(dog_name)
c1 = Cat(cat_name)

d1.display()
d1.sound()

c1.display()
c1.sound()
