class ProductList:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def __contains__(self, product):
        return product in self.products


product_list = ProductList()

n = int(input("Enter number of products: "))

for i in range(n):
    product = input("Enter product name: ")
    product_list.add_product(product)

search_product = input("Enter product to search: ")

if search_product in product_list:
    print("Product found")
else:
    print("Product not found")
