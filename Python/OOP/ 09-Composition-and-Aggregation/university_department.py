class Department:
    def __init__(self, name, hod):
        self.name = name
        self.hod = hod

    def display(self):
        print("Department:", self.name)
        print("Head of Department:", self.hod)


class University:
    def __init__(self, name, departments):
        self.name = name
        self.departments = departments

    def display(self):
        print("University:", self.name)

        for department in self.departments:
            department.display()


departments = []

n = int(input("Enter number of departments: "))

for i in range(n):
    name = input("Enter department name: ")
    hod = input("Enter HOD name: ")

    departments.append(Department(name, hod))

university_name = input("Enter university name: ")

university = University(university_name, departments)
university.display()
