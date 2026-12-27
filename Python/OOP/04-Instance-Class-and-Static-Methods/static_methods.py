class Calculator:
    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b != 0:
            return a / b
        return "Cannot divide by zero"


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Multiplication:", Calculator.multiply(a, b))
print("Division:", Calculator.divide(a, b))
