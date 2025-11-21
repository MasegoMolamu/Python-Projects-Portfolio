"""
Created on Thur Jun 5 17:10:49 2025

@author: Masego
"""
from datetime import datetime, timedelta  # Import date handling

class Book:
    def __init__(self, title, author, isbn):
        self.title = title  # Book title
        self.author = author  # Book author
        self.isbn = isbn  # Book ISBN
        self.is_borrowed = False  # Borrow status
        self.borrower = None  # Current borrower
        self.due_date = None  # Book due date

    def borrow(self, patron):
        if not self.is_borrowed:
            self.is_borrowed = True  # Mark as borrowed
            self.borrower = patron  # Assign patron
            self.due_date = datetime.now() + timedelta(days=14)  # Set due date
            patron.borrowed.append(self)  # Add to patron's list
            print(f"📖 {patron.name} borrowed \"{self.title}\" – Due: {self.due_date.strftime('%Y-%m-%d')} ✅")
        else:
            print(f"❌ \"{self.title}\" is already borrowed!")

    def return_book(self):
        if self.is_borrowed:
            patron = self.borrower  # Reference borrower
            self.is_borrowed = False  # Update status
            self.borrower = None  # Clear borrower
            self.due_date = None  # Clear due date
            patron.borrowed.remove(self)  # Remove from patron list
            print(f"{patron.name} returned \"{self.title}\"")
        else:
            print(f"⚠️ \"{self.title}\" is not currently borrowed!")

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} | ISBN: {self.isbn} ({status})"

class Patron:
    def __init__(self, name):
        self.name = name  # Patron name
        self.borrowed = []  # Borrowed books list

    def show_books(self):
        if not self.borrowed:
            print(f"👩🏽 {self.name} has no books")
        else:
            print(f"👩🏽{self.name}'s borrowed books:")
            for book in self.borrowed:
                print(f"  📚 {book.title} – Due: {book.due_date.strftime('%Y-%m-%d')}")

class Library:
    def __init__(self):
        self.books = []  # Book collection
        self.patrons = []  # Patron list
        self.setup()  # Load defaults

    def setup(self):
        default_books = [
            ("The Hunger Games", "Suzanne Collins", "9780439023528"),
            ("Catching Fire", "Suzanne Collins", "9780439023498"),
            ("Mockingjay", "Suzanne Collins", "9780439023511")
        ]
        for title, author, isbn in default_books:
            self.add_book(Book(title, author, isbn))

        default_patrons = ["Masego", "Thato"]
        for name in default_patrons:
            self.add_patron(Patron(name))

    def add_book(self, book):
        if book.title not in [b.title for b in self.books]:
            self.books.append(book)
            print(f"✅ Added: \"{book.title}\"")
        else:
            print(f"⚠️ \"{book.title}\" is already in the library!")

    def add_patron(self, patron):
        if patron.name not in [p.name for p in self.patrons]:
            self.patrons.append(patron)
            print(f"👩🏽 Added patron: {patron.name}")
        else:
            print(f"⚠️ Patron {patron.name} already exists!")

    def borrow(self, patron_name, book_title):
        patron = next((p for p in self.patrons if p.name == patron_name), None)
        book = next((b for b in self.books if b.title == book_title), None)
        if patron and book:
            book.borrow(patron)
        else:
            print("🚫 Invalid patron or book!")

    def return_book(self, book_title):
        book = next((b for b in self.books if b.title == book_title), None)
        if book:
            book.return_book()
        else:
            print("🚫 Invalid book!")

    def show_available(self):
        available_books = [book for book in self.books if not book.is_borrowed]
        if available_books:
            print("📚 Available books:")
            for book in available_books:
                print(f"  \"{book.title}\" by {book.author} | ISBN: {book.isbn}")
        else:
            print("⚠️ No books available!")

# Demo the library system
lib = Library()
print("\nInitial setup:")
lib.show_available()

print("\nBorrowing books:")
lib.borrow("Masego", "The Hunger Games")
lib.borrow("Thato", "Catching Fire")

print("\nCurrent status:")
next(p for p in lib.patrons if p.name == "Masego").show_books()
next(p for p in lib.patrons if p.name == "Thato").show_books()

print("\nReturning book:")
lib.return_book("The Hunger Games")

print("\nFinal availability:")
lib.show_available()
