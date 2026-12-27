class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


name = input("Enter student name: ")
age = int(input("Enter age: "))

s1 = Student(name, age)
s1.display()

new_name = input("Enter updated name: ")
s1.name = new_name

print("\nAfter Updating")
s1.display()
