class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no


class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary


class TeachingAssistant(Student, Employee):
    def __init__(self, name, roll_no, salary):
        Student.__init__(self, name, roll_no)
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Salary:", self.salary)


name = input("Enter name: ")
roll_no = int(input("Enter roll number: "))
salary = float(input("Enter salary: "))

ta = TeachingAssistant(name, roll_no, salary)
ta.display()
