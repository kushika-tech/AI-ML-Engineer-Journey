class Student:
    college = "Unknown"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_college(cls, college_name):
        cls.college = college_name

    def display(self):
        print("Name:", self.name)
        print("College:", self.college)


college = input("Enter college name: ")
Student.change_college(college)

n = int(input("Enter number of students: "))

students = []

for i in range(n):
    name = input("Enter student name: ")
    students.append(Student(name))

for student in students:
    student.display()
