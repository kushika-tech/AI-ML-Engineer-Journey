def find_gcd(a, b):
    while b:
        a, b = b, a % b

    return a

def find_lcm(a, b):
    return abs(a * b) // find_gcd(a, b)

print("LCM:", find_lcm(12, 18))
