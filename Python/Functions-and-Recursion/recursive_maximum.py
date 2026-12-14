def find_max(numbers):
    if len(numbers) == 1:
        return numbers[0]

    maximum = find_max(numbers[1:])

    if numbers[0] > maximum:
        return numbers[0]

    return maximum

nums = [12, 45, 23, 67, 34]

print("Maximum:", find_max(nums))
