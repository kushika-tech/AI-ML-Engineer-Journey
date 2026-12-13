import string

text = input("Enter a sentence: ").lower()

letters = set(text)

if set(string.ascii_lowercase).issubset(letters):
    print("Pangram")
else:
    print("Not a Pangram")
