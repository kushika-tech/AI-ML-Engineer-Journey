file_name = input("Enter file name: ")

try:
    with open(file_name, "r") as file:
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("File not found!")
