student = {
    "name": "abx",
    "branch": "AIML",
    "year": "Third"
}

inverted = {}

for key, value in student.items():
    inverted[value] = key

print(inverted)
