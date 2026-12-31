class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def display(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, monthly_salary):
        super().__init__(name, employee_id)
        self.monthly_salary = monthly_salary

    def display(self):
        super().display()
        print("Monthly Salary:", self.monthly_salary)


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hours, rate):
        super().__init__(name, employee_id)
        self.hours = hours
        self.rate = rate

    def display(self):
        super().display()
        print("Working Hours:", self.hours)
        print("Total Salary:", self.hours * self.rate)


name = input("Enter employee name: ")
employee_id = input("Enter employee ID: ")

choice = input("Enter employee type (full/part): ").lower()

if choice == "full":
    salary = float(input("Enter monthly salary: "))
    employee = FullTimeEmployee(name, employee_id, salary)

elif choice == "part":
    hours = float(input("Enter working hours: "))
    rate = float(input("Enter hourly rate: "))
    employee = PartTimeEmployee(name, employee_id, hours, rate)

else:
    print("Invalid employee type")
    exit()

employee.display()
