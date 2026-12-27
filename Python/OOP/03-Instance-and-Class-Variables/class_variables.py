class Student:
    college = "GITAM"

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("College:", Student.college)


name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))

s1 = Student(name, roll_no)
s1.display()
