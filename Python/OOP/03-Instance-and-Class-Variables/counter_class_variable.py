class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1

    def display(self):
        print("Total objects created:", Counter.count)


n = int(input("Enter number of objects: "))

objects = []

for i in range(n):
    obj = Counter()
    objects.append(obj)

objects[-1].display()
