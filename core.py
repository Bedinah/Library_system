from datetime import datetime
from typing import List, Optional


class Book:

    def __init__(self, title: str, author: str, pages: int):

        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False
        self.borrowed_by = None

    def __str__(self) -> str:

        return f"{self.title} by {self.author}"

    def __repr__(self) -> str:

        return (f"Book(title='{self.title}', author='{self.author}', "
                f"pages={self.pages}, borrowed={self.is_borrowed})")

    def __len__(self) -> int:

        return self.pages

    def __eq__(self, other) -> bool:

        if not isinstance(other, Book):
            return NotImplemented
        return (self.title.lower() == other.title.lower() and
                self.author.lower() == other.author.lower())

    def __hash__(self):

        return hash((self.title.lower(), self.author.lower()))


class Library:

    def __init__(self, name: str):

        self.name = name
        self.books: List[Book] = []

    def __len__(self) -> int:

        return len(self.books)

    def __getitem__(self, index: int) -> Book:

        return self.books[index]

    def __iter__(self):

        return iter(self.books)

    def __str__(self) -> str:

        return f"{self.name} Library ({len(self.books)} books)"

    def add_book(self, book: Book) -> None:

        if book in self.books:
            raise ValueError(f"Book '{book}' already exists in the library")
        self.books.append(book)
        print(f"✅ Added: {book}")

    def remove_book(self, book: Book) -> None:

        if book not in self.books:
            raise ValueError(f"Book '{book}' not found in library")
        self.books.remove(book)
        print(f"🗑️  Removed: {book}")

    def find_book(self, title: str) -> Optional[Book]:

        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title: str, borrower: str) -> bool:

        book = self.find_book(title)
        if not book:
            print(f"❌ Book '{title}' not found")
            return False

        if book.is_borrowed:
            print(f"❌ Book '{book}' is already borrowed by {book.borrowed_by}")
            return False

        book.is_borrowed = True
        book.borrowed_by = borrower
        print(f"📖 '{book}' borrowed by {borrower}")
        return True

    def return_book(self, title: str) -> bool:

        book = self.find_book(title)
        if not book:
            print(f"❌ Book '{title}' not found")
            return False

        if not book.is_borrowed:
            print(f"❌ Book '{book}' was not borrowed")
            return False

        borrower = book.borrowed_by
        book.is_borrowed = False
        book.borrowed_by = None
        print(f"📚 '{book}' returned by {borrower}")
        return True

    def list_available_books(self) -> List[Book]:

        return [book for book in self.books if not book.is_borrowed]

    def list_borrowed_books(self) -> List[Book]:

        return [book for book in self.books if book.is_borrowed]
