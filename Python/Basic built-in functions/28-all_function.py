numbers = list(map(int, input("Enter numbers: ").split()))
result = all(num > 0 for num in numbers)

print("All numbers are positive:", result)
