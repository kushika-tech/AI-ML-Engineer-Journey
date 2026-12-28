class Father:
    def __init__(self, father_name):
        self.father_name = father_name


class Mother:
    def __init__(self, mother_name):
        self.mother_name = mother_name


class Child(Father, Mother):
    def __init__(self, child_name, father_name, mother_name):
        Father.__init__(self, father_name)
        Mother.__init__(self, mother_name)
        self.child_name = child_name

    def display(self):
        print("Child:", self.child_name)
        print("Father:", self.father_name)
        print("Mother:", self.mother_name)


child = input("Enter child name: ")
father = input("Enter father name: ")
mother = input("Enter mother name: ")

c1 = Child(child, father, mother)
c1.display()
