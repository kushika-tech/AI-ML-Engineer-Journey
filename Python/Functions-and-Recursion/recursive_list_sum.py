def list_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])

nums = [10, 20, 30, 40, 50]

print("List sum:", list_sum(nums))
