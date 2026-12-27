class Employee:
    company = "Unknown"

    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def display(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Company:", Employee.company)


Employee.company = input("Enter company name: ")

n = int(input("Enter number of employees: "))

employees = []

for i in range(n):
    name = input("Enter employee name: ")
    emp_id = int(input("Enter employee ID: "))

    employees.append(Employee(name, emp_id))

print("\nEmployee Details")

for employee in employees:
    employee.display()
