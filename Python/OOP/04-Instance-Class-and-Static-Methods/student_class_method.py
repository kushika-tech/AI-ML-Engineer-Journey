class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    @classmethod
    def update_school(cls, school_name):
        cls.school = school_name

    def display(self):
        print("Student:", self.name)
        print("School:", Student.school)


n = int(input("Enter number of students: "))

students = []

for i in range(n):
    name = input("Enter student name: ")
    students.append(Student(name))

school = input("Enter new school name: ")
Student.update_school(school)

for student in students:
    student.display()
