class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def update_marks(self, new_marks):
        self.marks = new_marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)


name = input("Enter student name: ")
marks = float(input("Enter current marks: "))

s1 = Student(name, marks)

print("\nBefore Updating")
s1.display()

new_marks = float(input("\nEnter updated marks: "))
s1.update_marks(new_marks)

print("\nAfter Updating")
s1.display()
