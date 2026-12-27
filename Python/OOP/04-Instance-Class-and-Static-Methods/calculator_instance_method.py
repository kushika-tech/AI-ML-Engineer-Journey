class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def multiply(self):
        return self.a * self.b

    def power(self):
        return self.a ** self.b


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

c = Calculator(a, b)

print("Addition:", c.add())
print("Multiplication:", c.multiply())
print("Power:", c.power())
