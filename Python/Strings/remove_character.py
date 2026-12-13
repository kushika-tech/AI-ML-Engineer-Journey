text = input("Enter a string: ")
ch = input("Enter character to remove: ")

result = ""

for char in text:
    if char != ch:
        result += char

print("Result:", result)
