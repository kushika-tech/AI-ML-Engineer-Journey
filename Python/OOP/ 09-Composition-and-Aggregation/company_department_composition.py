class Department:
    def __init__(self, name, employee_count):
        self.name = name
        self.employee_count = employee_count

    def display(self):
        print("Department:", self.name)
        print("Employees:", self.employee_count)


class Company:
    def __init__(self, company_name):
        self.company_name = company_name
        self.departments = []

    def add_department(self, name, employee_count):
        department = Department(name, employee_count)
        self.departments.append(department)

    def display(self):
        print("\nCompany:", self.company_name)

        for department in self.departments:
            department.display()


company_name = input("Enter company name: ")
company = Company(company_name)

n = int(input("Enter number of departments: "))

for i in range(n):
    name = input("Enter department name: ")
    employee_count = int(input("Enter employee count: "))

    company.add_department(name, employee_count)

company.display()
