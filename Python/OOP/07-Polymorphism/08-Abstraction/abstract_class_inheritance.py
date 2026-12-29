from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display_role(self):
        pass

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def display_role(self):
        print("Role: Student")
        print("Course:", self.course)


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display_role(self):
        print("Role: Teacher")
        print("Subject:", self.subject)


choice = input("Enter role (student/teacher): ").lower()
name = input("Enter name: ")
age = int(input("Enter age: "))

if choice == "student":
    course = input("Enter course: ")
    person = Student(name, age, course)

elif choice == "teacher":
    subject = input("Enter subject: ")
    person = Teacher(name, age, subject)

else:
    print("Invalid role")
    exit()

person.display_details()
person.display_role()
