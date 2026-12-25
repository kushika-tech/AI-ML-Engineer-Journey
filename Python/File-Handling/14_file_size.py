import os
file_name = input("Enter file name: ")

if os.path.exists(file_name):
    size = os.path.getsize(file_name)
    print("File size:", size, "bytes")
else:
    print("File not found!")
