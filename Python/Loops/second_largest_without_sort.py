numbers = [12, 45, 23, 67, 34, 67]

largest = float('-inf')
second = float('-inf')

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif largest > num > second:
        second = num

if second == float('-inf'):
    print("Second largest does not exist")
else:
    print("Second largest:", second)
