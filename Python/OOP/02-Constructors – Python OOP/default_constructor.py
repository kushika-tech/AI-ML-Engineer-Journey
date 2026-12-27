class Student:
    def __init__(self):
        self.name = input("Enter student name: ")
        self.age = int(input("Enter age: "))

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()
s1.display()
