class Student:
    def __init__(self, name, age=18, course="AIML"):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


name = input("Enter student name: ")
age = input("Enter age (optional): ")
course = input("Enter course (optional): ")

if age == "":
    s1 = Student(name)
elif course == "":
    s1 = Student(name, int(age))
else:
    s1 = Student(name, int(age), course)

s1.display()
