import sys

# one class
class Book: # Class must be `book`.
    def __init__(self, book_title, book_author, publication_year):
        self.book_title = book_title
        self.book_author = book_author
        self.publication_year = publication_year
        self.is_available = True

    def borrow_book(self): # borrow_book() - borrow a book (mark the book as unavailable)
        if self.is_available:
            self.is_available = False
            print(f"The book {book_title} is borrowed")
        else:
            print(f"{book_title} is not available for borrowing")

    def return_book(self): # return_book() - return a book (mark the book as available)
        if not self.is_available:
            self.is_available = True
            print(f"The book {book_title} is returned")
        else:
            print("You don't have that book!")


    def display(self): # display_info() - display book information and availability status
        return (f"Book Title: {self.book_title}\n"
                f"Book Author: {self.book_author}\n"
                f"Year Published: {self.publication_year}\n"
                f"Is Available: {self.is_available}")

    def is_available(self): # is_available() - boolean
        return self.is_available

book_title = input("Enter book title: ") # book title
book_author = input("Enter book author: ") # author name
publication_year = input("Enter publication year: ") # publication year
book = Book(book_title, book_author, publication_year)
while True:
    choice = input("\nWhat do you want to do with the book? (borrow/return/display/exit): ") # user choice (borrow, return, display information)
    match choice:
        case "borrow":
            book.borrow_book()
        case "return":
            book.return_book()
        case "display":
            print(book.display()) # print() - display output
        case "exit":
            sys.exit(0)
        case _:
            print("Invalid input")