class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")


marks = float(input("Enter marks: "))

s1 = Student(marks)

print("Current Marks:", s1.get_marks())

new_marks = float(input("Enter updated marks: "))
s1.set_marks(new_marks)

print("Updated Marks:", s1.get_marks())
