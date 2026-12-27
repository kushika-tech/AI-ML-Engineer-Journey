class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def display(self):
        print("\nBook Details")
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)


title = input("Enter book title: ")
author = input("Enter author name: ")
pages = int(input("Enter number of pages: "))

b1 = Book(title, author, pages)
b1.display()
