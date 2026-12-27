class Employee:
    company = "Unknown"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    @classmethod
    def set_company(cls, company):
        cls.company = company

    @classmethod
    def display_count(cls):
        print("Total Employees:", cls.employee_count)

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)


company = input("Enter company name: ")
Employee.set_company(company)

n = int(input("Enter number of employees: "))

employees = []

for i in range(n):
    name = input("Enter employee name: ")
    salary = float(input("Enter salary: "))
    employees.append(Employee(name, salary))

print("\nEmployee Details")

for employee in employees:
    employee.display()

Employee.display_count()
