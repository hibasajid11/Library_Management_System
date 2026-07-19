"""
book_manager.py
----------------
All functions related to managing books: adding, removing, searching, listing.
Works directly on data_store.books and data_store.isbn_set.
"""

import data_store


def add_book(isbn, title, author, copies=1):
    """Add a new book. ISBN must be unique (enforced via isbn_set)."""
    if isbn in data_store.isbn_set:
        data_store.books[isbn]["total_copies"] += copies
        data_store.books[isbn]["available_copies"] += copies
        print(f"ISBN already exists -> increased copies of "
              f"'{data_store.books[isbn]['title']}' by {copies}.")
    else:
        data_store.books[isbn] = {
            "title": title,
            "author": author,
            "total_copies": copies,
            "available_copies": copies,
        }
        data_store.isbn_set.add(isbn)
        print(f"Book '{title}' added successfully with ISBN {isbn}.")


def remove_book(isbn):
    if isbn in data_store.isbn_set:
        del data_store.books[isbn]
        data_store.isbn_set.remove(isbn)
        print("Book removed.")
    else:
        print("ISBN not found.")


def search_book(keyword):
    """Return list of (isbn, info) whose title/author contains keyword."""
    keyword = keyword.lower()
    results = []
    for isbn, info in data_store.books.items():
        if keyword in info["title"].lower() or keyword in info["author"].lower():
            results.append((isbn, info))
    return results


def list_books():
    return list(data_store.books.items())
