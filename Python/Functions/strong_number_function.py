def factorial(num):
    result = 1

    for i in range(1, num + 1):
        result *= i

    return result

def is_strong(num):
    total = 0

    for digit in str(num):
        total += factorial(int(digit))

    return total == num

number = int(input("Enter a number: "))

if is_strong(number):
    print("Strong number")
else:
    print("Not a strong number")
