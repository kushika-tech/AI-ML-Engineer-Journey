class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("\nRoll Number:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks)


students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll_no = int(input("Enter roll number: "))
    name = input("Enter student name: ")

    marks = []
    for j in range(3):
        mark = float(input(f"Enter marks for subject {j + 1}: "))
        marks.append(mark)

    students.append(Student(roll_no, name, marks))

for student in students:
    student.display()
    print("Percentage:", student.calculate_percentage())
