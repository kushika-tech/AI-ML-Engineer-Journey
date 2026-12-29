class Calculator:
    def add(self, a, b):
        return a + b


calc = Calculator()

print("1. Add integers")
print("2. Add decimal numbers")
print("3. Join strings")

choice = int(input("Enter your choice: "))

if choice == 1:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
elif choice == 2:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
elif choice == 3:
    a = input("Enter first string: ")
    b = input("Enter second string: ")
else:
    print("Invalid choice")
    exit()

print("Result:", calc.add(a, b))
