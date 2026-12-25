file_name = input("Enter file name: ")
content = input("Enter content to append: ")

with open(file_name, "a") as file:
    file.write("\n" + content)

print("Content appended successfully!")
