file_name = input("Enter file name: ")

try:
    with open(file_name, "r") as file:
        content = file.read()

    print("Total characters:", len(content))

except FileNotFoundError:
    print("File not found!")
