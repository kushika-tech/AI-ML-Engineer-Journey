def list_product(arr, n):
    if n == 0:
        return 1

    return arr[n - 1] * list_product(arr, n - 1)


arr = list(map(int, input("Enter list elements: ").split()))

print("Product:", list_product(arr, len(arr)))
