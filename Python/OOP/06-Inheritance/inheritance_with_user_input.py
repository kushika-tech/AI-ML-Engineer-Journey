class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, course, marks):
        super().__init__(name, age)
        self.course = course
        self.marks = marks

    def display_student(self):
        self.display_person()
        print("Course:", self.course)
        print("Marks:", self.marks)


name = input("Enter name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")
marks = float(input("Enter marks: "))

s1 = Student(name, age, course, marks)
s1.display_student()
