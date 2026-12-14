def binary_search(numbers, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    if target < numbers[mid]:
        return binary_search(numbers, low, mid - 1, target)

    return binary_search(numbers, mid + 1, high, target)

nums = [10, 20, 30, 40, 50, 60]
target = 40

result = binary_search(nums, 0, len(nums) - 1, target)

print("Element found at index:", result)
