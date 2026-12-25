file_name = input("Enter file name: ")

try:
    with open(file_name, "r") as file:
        content = file.read().lower()

    count = 0

    for char in content:
        if char in "aeiou":
            count += 1

    print("Total vowels:", count)

except FileNotFoundError:
    print("File not found!")
