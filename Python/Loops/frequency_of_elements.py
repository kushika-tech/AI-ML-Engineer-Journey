numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
visited = []

for num in numbers:
    if num not in visited:
        count = 0

        for item in numbers:
            if item == num:
                count += 1

        print(num, "appears", count, "times")
        visited.append(num)
