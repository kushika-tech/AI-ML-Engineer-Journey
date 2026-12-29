class Student:
    def display(self):
        name = input("Enter student name: ")
        print("Student:", name)


class Teacher:
    def display(self):
        name = input("Enter teacher name: ")
        print("Teacher:", name)


def show_details(obj):
    obj.display()


student = Student()
teacher = Teacher()

show_details(student)
show_details(teacher)
