import os
file_name = input("Enter file name to delete: ")

if os.path.exists(file_name):
    os.remove(file_name)
    print("File deleted successfully!")
else:
    print("File not found!")
