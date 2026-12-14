a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd_a, gcd_b = a, b

while gcd_b != 0:
    gcd_a, gcd_b = gcd_b, gcd_a % gcd_b

if a == 0 or b == 0:
    lcm = 0
else:
    lcm = abs(a * b) // gcd_a

print("LCM:", lcm)
