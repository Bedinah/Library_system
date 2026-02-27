from .core import Book, Library
from .utils import track_access, permission_check, borrow_item, Magazine

__version__ = "1.0.0"
__author__ = "Your Name"
__all__ = [
    "Book",
    "Library",
    "track_access",
    "permission_check",
    "borrow_item",
    "Magazine",
]