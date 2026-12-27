class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __calculate(self):
        return self.a + self.b

    def display(self):
        print("First Number:", self.a)
        print("Second Number:", self.b)
        print("Sum:", self.__calculate())


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

c = Calculator(a, b)
c.display()
