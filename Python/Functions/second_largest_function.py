def second_largest(numbers):
    unique_numbers = list(set(numbers))
    unique_numbers.sort()

    if len(unique_numbers) < 2:
        return None

    return unique_numbers[-2]

nums = [10, 25, 8, 40, 25, 30]
print("Second largest:", second_largest(nums))
