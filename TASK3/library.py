'''
Library using Book objects.
'''

class Book:

    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author

class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):

        print("\nBook List")

        for book in self.books:
            print(book.isbn, "-", book.title, "-", book.author)

library = Library()

for i in range(3):

    print("\nBook", i + 1)

    isbn = input("ISBN: ")
    title = input("Title: ")
    author = input("Author: ")

    b = Book(isbn, title, author)

    library.add_book(b)

library.display_books()