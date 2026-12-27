class Student:
    college = "Unknown"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("College:", Student.college)

    @classmethod
    def change_college(cls, college):
        cls.college = college

    @staticmethod
    def calculate_grade(marks):
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 50:
            return "C"
        else:
            return "Fail"


name = input("Enter student name: ")
marks = float(input("Enter marks: "))
college = input("Enter college name: ")

s1 = Student(name, marks)

Student.change_college(college)

print("\nStudent Details")
s1.display()

print("Grade:", Student.calculate_grade(marks))
