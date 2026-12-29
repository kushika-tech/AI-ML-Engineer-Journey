from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, hours, hourly_rate):
        super().__init__(name)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours * self.hourly_rate


choice = input("Enter employee type (full/part): ").lower()
name = input("Enter employee name: ")

if choice == "full":
    salary = float(input("Enter monthly salary: "))
    employee = FullTimeEmployee(name, salary)

elif choice == "part":
    hours = float(input("Enter working hours: "))
    rate = float(input("Enter hourly rate: "))
    employee = PartTimeEmployee(name, hours, rate)

else:
    print("Invalid employee type")
    exit()

print("Employee:", employee.name)
print("Salary:", employee.calculate_salary())
