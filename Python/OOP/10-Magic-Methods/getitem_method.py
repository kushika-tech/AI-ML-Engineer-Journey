class StudentList:
    def __init__(self, students):
        self.students = students

    def __getitem__(self, index):
        return self.students[index]


students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    students.append(name)

student_list = StudentList(students)

index = int(input("Enter index to access: "))

if 0 <= index < len(student_list.students):
    print("Student:", student_list[index])
else:
    print("Invalid index")
