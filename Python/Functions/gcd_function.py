def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return a
int a=int(input("enter the number : ")
int b=int(input("enter the number : ")
print("GCD:", find_gcd(a, b))
