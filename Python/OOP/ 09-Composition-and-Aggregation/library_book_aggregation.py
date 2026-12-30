class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print("Book Title:", self.title)
        print("Author:", self.author)


class Library:
    def __init__(self, name, book):
        self.name = name
        self.book = book

    def display(self):
        print("Library:", self.name)
        self.book.display()


title = input("Enter book title: ")
author = input("Enter author name: ")
library_name = input("Enter library name: ")

book = Book(title, author)
library = Library(library_name, book)

library.display()
