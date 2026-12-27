class Employee:
    def display(self, name, emp_id, salary):
        print("\nEmployee Details")
        print("Name:", name)
        print("Employee ID:", emp_id)
        print("Salary:", salary)


name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
salary = float(input("Enter salary: "))

e1 = Employee()
e1.display(name, emp_id, salary)
