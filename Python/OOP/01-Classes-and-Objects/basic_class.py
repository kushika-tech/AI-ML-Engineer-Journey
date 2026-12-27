class Student:
    def display(self, name, age):
        print("Name:", name)
        print("Age:", age)


name = input("Enter student name: ")
age = int(input("Enter age: "))

s1 = Student()
s1.display(name, age)
