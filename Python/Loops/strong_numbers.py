import math

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for num in range(start, end + 1):
    total = 0

    for digit in str(num):
        total += math.factorial(int(digit))

    if total == num:
        print(num)
