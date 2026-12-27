class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated")
        else:
            print("Marks must be between 0 and 100")

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.__marks)


name = input("Enter student name: ")
marks = float(input("Enter marks: "))

s1 = Student(name, marks)

s1.display()

new_marks = float(input("Enter new marks: "))
s1.update_marks(new_marks)

print("\nUpdated Details")
s1.display()
