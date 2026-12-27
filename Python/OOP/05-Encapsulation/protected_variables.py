class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self._salary)


name = input("Enter employee name: ")
salary = float(input("Enter salary: "))

e1 = Employee(name, salary)
e1.display()

new_salary = float(input("Enter updated salary: "))
e1._salary = new_salary

print("\nUpdated Details")
e1.display()
