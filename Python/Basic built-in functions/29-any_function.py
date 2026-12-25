numbers = list(map(int, input("Enter numbers: ").split()))
result = any(num % 2 == 0 for num in numbers)

print("At least one even number:", result)
