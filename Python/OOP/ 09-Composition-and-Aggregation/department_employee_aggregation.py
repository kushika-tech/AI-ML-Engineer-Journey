class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


class Department:
    def __init__(self, department_name, employees):
        self.department_name = department_name
        self.employees = employees

    def display(self):
        print("Department:", self.department_name)

        for employee in self.employees:
            employee.display()


employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    name = input("Enter employee name: ")
    salary = float(input("Enter salary: "))

    employees.append(Employee(name, salary))

department_name = input("Enter department name: ")

department = Department(department_name, employees)
department.display()
