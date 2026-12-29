class Circle:
    def area(self, radius):
        return 3.14 * radius * radius


class Rectangle:
    def area(self, length, breadth):
        return length * breadth


class Square:
    def area(self, side):
        return side * side


choice = input("Enter shape (circle/rectangle/square): ").lower()

if choice == "circle":
    radius = float(input("Enter radius: "))
    obj = Circle()
    print("Area:", obj.area(radius))

elif choice == "rectangle":
    length = float(input("Enter length: "))
    breadth = float(input("Enter breadth: "))
    obj = Rectangle()
    print("Area:", obj.area(length, breadth))

elif choice == "square":
    side = float(input("Enter side: "))
    obj = Square()
    print("Area:", obj.area(side))

else:
    print("Invalid shape")
