file_name = input("Enter file name: ")

try:
    with open(file_name, "r") as file:
        lines = file.readlines()

    print("Total lines:", len(lines))

except FileNotFoundError:
    print("File not found!")
