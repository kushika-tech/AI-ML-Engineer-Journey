import os

file_name = input("Enter file name: ")

extension = os.path.splitext(file_name)[1]

if extension:
    print("File extension:", extension)
else:
    print("No extension found!")
