class Calculator:
    def add(self, a, b, c=0):
        return a + b + c


calc = Calculator()

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number (enter 0 to skip): "))

print("Sum:", calc.add(a, b, c))
