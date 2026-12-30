class Number:
    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        return Number(self.value * other.value)


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

n1 = Number(a)
n2 = Number(b)

result = n1 * n2

print("Product:", result.value)
