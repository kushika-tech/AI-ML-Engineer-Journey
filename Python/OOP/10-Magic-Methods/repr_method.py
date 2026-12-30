class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}')"


title = input("Enter book title: ")
author = input("Enter author name: ")

book = Book(title, author)

print(repr(book))
