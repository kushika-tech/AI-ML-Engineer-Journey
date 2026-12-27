class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

c = Calculator()

print("Addition:", c.add(a, b))
print("Subtraction:", c.subtract(a, b))
