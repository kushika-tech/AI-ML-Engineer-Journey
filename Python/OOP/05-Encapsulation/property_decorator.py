class Employee:
    def __init__(self, salary):
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value > 0:
            self.__salary = value
        else:
            print("Salary must be positive")


salary = float(input("Enter salary: "))

e1 = Employee(salary)

print("Current Salary:", e1.salary)

new_salary = float(input("Enter new salary: "))
e1.salary = new_salary

print("Updated Salary:", e1.salary)
