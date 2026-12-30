class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.roll_no == other.roll_no


roll1 = int(input("Enter first student roll number: "))
name1 = input("Enter first student name: ")

roll2 = int(input("Enter second student roll number: "))
name2 = input("Enter second student name: ")

s1 = Student(roll1, name1)
s2 = Student(roll2, name2)

if s1 == s2:
    print("Both students have the same roll number")
else:
    print("Students have different roll numbers")
