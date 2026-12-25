file_name = input("Enter file name: ")
old_word = input("Enter word to replace: ")
new_word = input("Enter replacement word: ")

try:
    with open(file_name, "r") as file:
        content = file.read()

    content = content.replace(old_word, new_word)

    with open(file_name, "w") as file:
        file.write(content)

    print("Word replaced successfully!")

except FileNotFoundError:
    print("File not found!")
