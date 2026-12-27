class Number:
    @staticmethod
    def check_even_odd(n):
        if n % 2 == 0:
            return "Even"
        return "Odd"

    @staticmethod
    def check_prime(n):
        if n < 2:
            return False

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False

        return True


n = int(input("Enter a number: "))

print("Even/Odd:", Number.check_even_odd(n))
print("Prime:", Number.check_prime(n))
