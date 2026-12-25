file_name = input("Enter file name: ")
search_word = input("Enter word to search: ")

try:
    with open(file_name, "r") as file:
        content = file.read()

    if search_word.lower() in content.lower():
        print("Word found in file!")
    else:
        print("Word not found!")

except FileNotFoundError:
    print("File not found!")
