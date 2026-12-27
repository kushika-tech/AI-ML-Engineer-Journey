class Employee:
    def __init__(self, name, emp_id, salary, experience):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
        self.experience = experience

    def display(self):
        print("\nEmployee Details")
        print("Name:", self.name)
        print("ID:", self.emp_id)
        print("Salary:", self.salary)
        print("Experience:", self.experience, "years")


name = input("Enter employee name: ")
emp_id = int(input("Enter employee ID: "))
salary = float(input("Enter salary: "))
experience = int(input("Enter experience: "))

e1 = Employee(name, emp_id, salary, experience)
e1.display()
