class DateValidator:
    @staticmethod
    def is_leap_year(year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    @staticmethod
    def is_valid_date(day, month, year):
        if year < 1 or month < 1 or month > 12:
            return False

        days = [31, 29 if DateValidator.is_leap_year(year) else 28,
                31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        return 1 <= day <= days[month - 1]


day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

if DateValidator.is_valid_date(day, month, year):
    print("Valid date")
else:
    print("Invalid date")
