from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14 * self.radius * self.radius


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side * self.side


choice = input("Enter shape (circle/square): ").lower()

if choice == "circle":
    radius = float(input("Enter radius: "))
    shape = Circle(radius)

elif choice == "square":
    side = float(input("Enter side: "))
    shape = Square(side)

else:
    print("Invalid shape")
    exit()

print("Area:", shape.calculate_area())
