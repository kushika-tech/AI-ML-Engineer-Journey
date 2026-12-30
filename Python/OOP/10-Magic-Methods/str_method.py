class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student Name: {self.name}, Age: {self.age}"


name = input("Enter student name: ")
age = int(input("Enter student age: "))

student = Student(name, age)

print(student)
