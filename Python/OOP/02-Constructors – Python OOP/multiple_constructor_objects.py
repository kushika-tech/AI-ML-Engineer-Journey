class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print("\nTitle:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


n = int(input("Enter number of books: "))

books = []

for i in range(n):
    print("\nEnter Book", i + 1, "Details")

    title = input("Enter title: ")
    author = input("Enter author: ")
    price = float(input("Enter price: "))

    b = Book(title, author, price)
    books.append(b)

print("\nAll Book Details")

for b in books:
    b.display()
