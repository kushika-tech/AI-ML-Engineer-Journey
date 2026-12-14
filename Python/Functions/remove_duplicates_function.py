def remove_duplicates(numbers):
    result = []

    for num in numbers:
        if num not in result:
            result.append(num)

    return result

nums = [1, 2, 3, 2, 4, 1, 5]
print(remove_duplicates(nums))
