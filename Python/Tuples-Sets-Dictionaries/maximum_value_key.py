marks = {
    "Maths": 85,
    "Python": 95,
    "English": 78,
    "Science": 90
}

subject = max(marks, key=marks.get)

print("Highest scoring subject:", subject)
print("Marks:", marks[subject])
