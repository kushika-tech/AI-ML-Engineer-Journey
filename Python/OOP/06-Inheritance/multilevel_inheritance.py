class Grandparent:
    def __init__(self, grandfather):
        self.grandfather = grandfather

    def display_grandparent(self):
        print("Grandfather:", self.grandfather)


class Parent(Grandparent):
    def __init__(self, grandfather, father):
        super().__init__(grandfather)
        self.father = father

    def display_parent(self):
        print("Father:", self.father)


class Child(Parent):
    def __init__(self, grandfather, father, child):
        super().__init__(grandfather, father)
        self.child = child

    def display(self):
        self.display_grandparent()
        self.display_parent()
        print("Child:", self.child)


grandfather = input("Enter grandfather name: ")
father = input("Enter father name: ")
child = input("Enter child name: ")

c1 = Child(grandfather, father, child)
c1.display()
