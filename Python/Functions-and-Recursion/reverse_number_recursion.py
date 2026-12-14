def reverse_number(n, result=0):
    if n == 0:
        return result

    return reverse_number(n // 10, result * 10 + n % 10)

print("Reversed number:", reverse_number(1234))
