class Student:
    def __init__(self, name, roll_no, marks, department):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.department = department

    def display(self):
        print("\nStudent Information")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("Department:", self.department)


name = input("Enter name: ")
roll_no = int(input("Enter roll number: "))
marks = float(input("Enter marks: "))
department = input("Enter department: ")

s1 = Student(name, roll_no, marks, department)
s1.display()
