file1 = input("Enter first file name: ")
file2 = input("Enter second file name: ")
output_file = input("Enter output file name: ")

try:
    with open(file1, "r") as f1:
        content1 = f1.read()

    with open(file2, "r") as f2:
        content2 = f2.read()

    with open(output_file, "w") as output:
        output.write(content1 + "\n" + content2)

    print("Files merged successfully!")

except FileNotFoundError:
    print("One or both input files not found!")
