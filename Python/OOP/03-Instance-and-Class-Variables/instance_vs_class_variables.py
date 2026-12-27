class Employee:
    company = "Google"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)


name1 = input("Enter first employee name: ")
salary1 = float(input("Enter first employee salary: "))

name2 = input("Enter second employee name: ")
salary2 = float(input("Enter second employee salary: "))

e1 = Employee(name1, salary1)
e2 = Employee(name2, salary2)

print("\nEmployee 1")
e1.display()

print("\nEmployee 2")
e2.display()
