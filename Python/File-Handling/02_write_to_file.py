file_name = input("Enter file name: ")
content = input("Enter content to write: ")

with open(file_name, "w") as file:
    file.write(content)

print("Content written successfully!")
