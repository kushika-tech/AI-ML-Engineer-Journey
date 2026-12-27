class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
        self.area = length * breadth
        self.perimeter = 2 * (length + breadth)

    def display(self):
        print("Length:", self.length)
        print("Breadth:", self.breadth)
        print("Area:", self.area)
        print("Perimeter:", self.perimeter)


length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

r1 = Rectangle(length, breadth)
r1.display()
