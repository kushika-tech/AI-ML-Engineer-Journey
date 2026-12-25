source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

try:
    with open(source, "r") as file:
        content = file.read()

    with open(destination, "w") as file:
        file.write(content)

    print("File copied successfully!")

except FileNotFoundError:
    print("Source file not found!")
