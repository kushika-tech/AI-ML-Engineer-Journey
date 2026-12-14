def to_binary(n):
    if n == 0:
        return ""

    return to_binary(n // 2) + str(n % 2)

number = 10

if number == 0:
    print("Binary: 0")
else:
    print("Binary:", to_binary(number))
