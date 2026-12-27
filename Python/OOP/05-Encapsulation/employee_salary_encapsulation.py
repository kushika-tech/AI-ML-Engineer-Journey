class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def update_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.__salary)


name = input("Enter employee name: ")
salary = float(input("Enter salary: "))

e1 = Employee(name, salary)

e1.display()

new_salary = float(input("Enter new salary: "))
e1.update_salary(new_salary)

print("\nUpdated Details")
e1.display()
