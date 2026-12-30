class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)


cart = ShoppingCart()

n = int(input("Enter number of items: "))

for i in range(n):
    item = input("Enter item name: ")
    cart.add_item(item)

print("Items:", cart.items)
print("Total items:", len(cart))
