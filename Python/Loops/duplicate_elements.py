numbers = [1, 2, 3, 4, 2, 5, 3, 6, 1]
duplicates = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j] and numbers[i] not in duplicates:
            duplicates.append(numbers[i])

print("Duplicates:", duplicates)
