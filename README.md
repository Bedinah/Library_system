# Smart Library System

A sophisticated library management system demonstrating advanced Python features including OOP, magic methods, decorators, closures, and duck typing.

## Features

- **Object-Oriented Design**: Clean class hierarchy with `Book` and `Library` classes
- **Magic Methods**: Full implementation of `__str__`, `__len__`, `__eq__`, `__getitem__`, etc.
- **Decorators**: Custom `@track_access` decorator for method logging
- **Closures**: `permission_check()` for role-based access control
- **Duck Typing**: Flexible `borrow_item()` function working with any object with a `.title` attribute
- **PEP 8 Compliant**: Follows Python style guidelines strictly

##  Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/library-system.git
cd library_system

# No external dependencies required (pure Python)
```

##  Usage

### Run the demonstration:
```bash
python -m library_system
```

### Use as a package:
```python
from library_system import Book, Library, track_access, borrow_item

# Create a library
library = Library("My Library")

# Create and add books
book = Book("Python 101", "John Doe", 300)
library.add_book(book, user_role="Admin")

# Borrow a book
library.borrow_book("Python 101", "Alice")

# Duck typing example
borrow_item(book, "Bob")
```

##  Class Documentation

### Book Class
```python
class Book:
    """Represents a book with title, author, and pages."""
    
    # Magic Methods:
    __str__()   # Returns "Title by Author"
    __len__()   # Returns number of pages
    __eq__()    # Compares books by title and author
    __hash__()  # Enables use in sets/dicts
```

### Library Class
```python
class Library:
    """Manages a collection of books."""
    
    # Magic Methods:
    __len__()      # Returns number of books
    __getitem__()  # Enables iteration and indexing
    __iter__()     # Returns iterator
    
    # Methods:
    add_book()      # Add a book (requires Admin role)
    remove_book()   # Remove a book
    borrow_book()   # Borrow a book (logged)
    return_book()   # Return a book (logged)
```

##  Method Resolution Order (MRO) Analysis

### Scenario: DigitalBook Inheriting from Book and Software
```python
class Software:
    def install(self):
        pass

class Book:
    def read(self):
        pass

class DigitalBook(Book, Software):
    def download(self):
        pass
```

### MRO Using C3 Linearization:
```
DigitalBook.__mro__
=> (DigitalBook, Book, Software, object)
```

### Explanation:

The C3 Linearization algorithm ensures a consistent method resolution order:

1. **DigitalBook**: Always checked first (the class itself)
2. **Book**: First parent in inheritance list
3. **Software**: Second parent in inheritance list  
4. **object**: Base class for all Python classes

### Why This Order?

- **Left-to-right**: Parents are checked in the order they appear in the class definition
- **Depth-first**: Each parent's hierarchy is fully explored before moving to the next
- **Monotonicity**: A class always appears before its parents
- **No duplicates**: Each class appears only once

### Verification:
```python
>>> DigitalBook.__mro__
(<class '__main__.DigitalBook'>, 
 <class '__main__.Book'>, 
 <class '__main__.Software'>, 
 <class 'object'>)

>>> DigitalBook.mro()
[DigitalBook, Book, Software, object]
```

### Practical Impact:

If both `Book` and `Software` had a method with the same name (e.g., `open()`), Python would call `Book.open()` first because `Book` appears before `Software` in the MRO.

## Duck Typing Demonstration

The `borrow_item()` function demonstrates Python's duck typing philosophy:
```python
def borrow_item(item, borrower):
    """Works with ANY object that has a .title attribute"""
    return item.title  # Duck typing in action!
```

### Works with:

✅ `Book` objects  
✅ `Magazine` objects  
✅ Any custom class with a `.title` attribute  
❌ Objects without `.title` (raises AttributeError)

**Philosophy**: "If it walks like a duck and quacks like a duck, it's a duck."

We don't check `isinstance(item, Book)`. We just try to access `.title`. If it exists, it works!

##  Code Style

This project strictly follows **PEP 8** guidelines:

- ✅ 4 spaces for indentation
- ✅ Max line length: 79 characters
- ✅ Docstrings for all modules, classes, and functions
- ✅ Type hints where appropriate
- ✅ Meaningful variable names
- ✅ Proper whitespace usage

**Verify with:**
```bash
pip install flake8
flake8 library_system/
```

##  Testing

Run the built-in demonstration:
```bash
python -m library_system
```

Expected output includes demonstrations of:
- OOP and magic methods
- Decorator logging
- Permission control
- Duck typing
- Library operations

##  Project Structure
```
library_system/
├── __init__.py      # Package exports
├── core.py          # Book and Library classes
├── utils.py         # Decorators and utilities
├── __main__.py      # Demonstration entry point
├── README.md        # This file
├── requirements.txt # Dependencies (none)
└── .gitignore      # Git ignore rules
```

##  Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

##  License

MIT License - feel free to use this project for learning and development.

##  Author

**Bazubagira**
- GitHub: [@Bedinah](https://github.com/Bedinah)
- Email: bernabazubagira@gmail.com

##  Acknowledgments

- Python Software Foundation for excellent documentation
- PEP 8 style guide
- C3 Linearization algorithm creators

---
