file_name = input("Enter file name: ")
n = int(input("How many lines do you want to enter? "))

with open(file_name, "w") as file:
    for i in range(n):
        line = input(f"Enter line {i + 1}: ")
        file.write(line + "\n")

print("All lines written successfully!")
