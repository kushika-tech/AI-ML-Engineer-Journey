class Person:
    def __init__(self, name):
        self.name = name

    def display_person(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def display_student(self):
        self.display_person()
        print("Roll Number:", self.roll_no)


name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))

s1 = Student(name, roll_no)
s1.display_student()
