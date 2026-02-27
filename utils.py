import functools
from datetime import datetime
from typing import Callable, Any


def track_access(func: Callable) -> Callable:

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

        # Format arguments
        args_repr = [repr(a) for a in args[1:]]  # Skip 'self'
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        all_args = ", ".join(args_repr + kwargs_repr)

        # Log the access
        print(f" [{timestamp}] Calling {func.__name__}({all_args})")

        # Execute the function
        result = func(*args, **kwargs)

        # Log completion
        print(f" [{timestamp}] Completed {func.__name__}")

        return result

    return wrapper


def permission_check(required_role: str) -> Callable:

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def wrapper(self, *args, user_role: str = "Guest", **kwargs):

            if user_role != required_role:
                raise PermissionError(
                    f" Access denied! Required role: '{required_role}', "
                    f"Your role: '{user_role}'"
                )

            print(
                f" Permission granted for {func.__name__} (Role: {user_role})")
            return func(self, *args, **kwargs)

        return wrapper

    return decorator


def borrow_item(item: Any, borrower: str) -> bool:

    # Duck typing: Check if it has .title, not if it IS a Book
    try:
        title = item.title
        print(f" Duck typing success! Borrowing '{title}' for {borrower}")
        return True
    except AttributeError:
        print(f" Cannot borrow: Item has no 'title' attribute")
        raise


class Magazine:

    def __init__(self, title: str, issue: int):
        self.title = title
        self.issue = issue

    def __str__(self):
        return f"{self.title} (Issue #{self.issue})"
