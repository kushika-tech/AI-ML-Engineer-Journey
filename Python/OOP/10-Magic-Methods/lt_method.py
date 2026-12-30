class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __lt__(self, other):
        return self.marks < other.marks


name1 = input("Enter first student name: ")
marks1 = float(input("Enter first student marks: "))

name2 = input("Enter second student name: ")
marks2 = float(input("Enter second student marks: "))

s1 = Student(name1, marks1)
s2 = Student(name2, marks2)

if s1 < s2:
    print(name1, "has fewer marks")
else:
    print(name2, "has fewer or equal marks")
