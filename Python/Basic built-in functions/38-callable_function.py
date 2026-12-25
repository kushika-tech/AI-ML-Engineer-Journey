def add(a, b):
    return a + b

value = input("Enter a number: ")

print("Is function callable:", callable(add))
print("Is string callable:", callable(value))
