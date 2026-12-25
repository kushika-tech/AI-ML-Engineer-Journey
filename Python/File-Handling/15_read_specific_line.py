file_name = input("Enter file name: ")
line_number = int(input("Enter line number: "))

try:
    with open(file_name, "r") as file:
        lines = file.readlines()

    if 1 <= line_number <= len(lines):
        print(lines[line_number - 1])
    else:
        print("Invalid line number!")

except FileNotFoundError:
    print("File not found!")
