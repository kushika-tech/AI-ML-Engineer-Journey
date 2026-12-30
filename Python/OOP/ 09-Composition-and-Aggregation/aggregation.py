class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)


class Department:
    def __init__(self, name, student):
        self.name = name
        self.student = student

    def display(self):
        print("Department:", self.name)
        self.student.display()


name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))
department_name = input("Enter department name: ")

student = Student(name, roll_no)
department = Department(department_name, student)

department.display()
