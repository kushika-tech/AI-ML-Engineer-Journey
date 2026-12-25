file_name = input("Enter file name: ")

try:
    with open(file_name, "r") as file:
        content = file.read()
        print("File Content:")
        print(content)

except FileNotFoundError:
    print("File does not exist!")
