def find_minimum(arr, n):
    if n == 1:
        return arr[0]

    return min(arr[n - 1], find_minimum(arr, n - 1))


arr = list(map(int, input("Enter list elements: ").split()))

if len(arr) > 0:
    print("Minimum:", find_minimum(arr, len(arr)))
else:
    print("List is empty")
