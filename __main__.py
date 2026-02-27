from library_system import Book, Library, track_access, permission_check, borrow_item, Magazine


# Apply decorators to Library methods
Library.borrow_book = track_access(Library.borrow_book)
Library.return_book = track_access(Library.return_book)
Library.add_book = permission_check("Admin")(Library.add_book)


def demonstrate_basic_features():

    print("\n" + "="*60)
    print("PART 1: OOP & MAGIC METHODS DEMONSTRATION")
    print("="*60 + "\n")

    # Create books
    book1 = Book("Python Crash Course", "Eric Matthes", 544)
    book2 = Book("Clean Code", "Robert Martin", 464)
    book3 = Book("Python Crash Course", "Eric Matthes", 544)  # Duplicate

    # Test __str__
    print(f" Book representation: {book1}")

    # Test __len__
    print(f" Number of pages: {len(book1)}")

    # Test __eq__
    print(f" book1 == book3: {book1 == book3}")
    print(f" book1 == book2: {book1 == book2}")

    # Create library
    library = Library("Central Library")
    print(f"\n  Created: {library}")

    # Add books (requires Admin role)
    try:
        library.add_book(book1, user_role="Admin")
        library.add_book(book2, user_role="Admin")
    except PermissionError as e:
        print(e)

    # Test __len__ on Library
    print(f"\n Total books in library: {len(library)}")

    # Test iteration (__getitem__)
    print("\n Iterating over library:")
    for book in library:
        print(f"  - {book}")

    return library


def demonstrate_decorators(library):
    """Demonstrate decorators and closures."""
    print("\n" + "="*60)
    print("PART 2: DECORATORS & CLOSURES DEMONSTRATION")
    print("="*60 + "\n")

    # Test track_access decorator
    print(" Testing @track_access decorator:")
    library.borrow_book("Python Crash Course", "Alice")
    library.return_book("Python Crash Course")

    # Test permission_check closure
    print("\n Testing permission_check closure:")
    new_book = Book("Design Patterns", "Gang of Four", 395)

    print("\n Attempting to add book as Guest:")
    try:
        library.add_book(new_book, user_role="Guest")
    except PermissionError as e:
        print(e)

    print("\n Attempting to add book as Admin:")
    try:
        library.add_book(new_book, user_role="Admin")
    except PermissionError as e:
        print(e)


def demonstrate_duck_typing():
    """Demonstrate duck typing."""
    print("\n" + "="*60)
    print("PART 3: DUCK TYPING DEMONSTRATION")
    print("="*60 + "\n")

    # Test with Book object
    book = Book("Fluent Python", "Luciano Ramalho", 792)
    borrow_item(book, "Bob")

    # Test with Magazine object (not a Book!)
    magazine = Magazine("National Geographic", 202)
    borrow_item(magazine, "Charlie")

    # Test with incompatible object
    print("\n❌ Testing with incompatible object:")
    try:
        borrow_item("Just a string", "Dave")
    except AttributeError as e:
        print(f"Caught expected error: {e}")


def demonstrate_advanced_features(library):
    """Demonstrate additional library features."""
    print("\n" + "="*60)
    print("ADDITIONAL FEATURES DEMONSTRATION")
    print("="*60 + "\n")

    # Borrow some books
    library.borrow_book("Python Crash Course", "Alice")
    library.borrow_book("Clean Code", "Bob")

    # List available books
    print("\n Available books:")
    for book in library.list_available_books():
        print(f"  - {book}")

    # List borrowed books
    print("\n Borrowed books:")
    for book in library.list_borrowed_books():
        print(f"  - {book} (by {book.borrowed_by})")

    # Try to borrow already borrowed book
    print("\n Attempting to borrow already borrowed book:")
    library.borrow_book("Python Crash Course", "Charlie")

    # Return books
    print("\n Returning books:")
    library.return_book("Python Crash Course")
    library.return_book("Clean Code")


def main():
    """Main demonstration function."""
    print("\n" + "🐍" + "="*58 + "🐍")
    print("   SMART LIBRARY SYSTEM - PYTHONIC DEMONSTRATION")
    print("🐍" + "="*58 + "🐍")

    try:
        # Part 1: Basic features
        library = demonstrate_basic_features()

        # Part 2: Decorators
        demonstrate_decorators(library)

        # Part 3: Duck typing
        demonstrate_duck_typing()

        # Additional features
        demonstrate_advanced_features(library)

        print("\n" + "="*60)
        print("✅ DEMONSTRATION COMPLETED SUCCESSFULLY!")
        print("="*60 + "\n")

    except Exception as e:
        print(f"\n Error occurred: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
