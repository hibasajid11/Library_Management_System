"""
borrow_manager.py
-------------------
Handles the core library transactions: borrowing and returning books.
Creates/updates entries in data_store.borrow_history, keyed by the
tuple (isbn, member_id, borrow_date).
"""

import datetime

import data_store
from config import DEFAULT_BORROW_DAYS
from fine_calculator import calculate_fine


def borrow_book(isbn, member_id, borrow_days=DEFAULT_BORROW_DAYS):
    if isbn not in data_store.isbn_set:
        print("Book not found.")
        return
    if member_id not in data_store.members:
        print("Member not found.")
        return
    if data_store.books[isbn]["available_copies"] <= 0:
        print("No copies available right now.")
        return

    borrow_date = datetime.date.today()
    due_date = borrow_date + datetime.timedelta(days=borrow_days)

    key = (isbn, member_id, borrow_date.isoformat())  # tuple key
    data_store.borrow_history[key] = {
        "due_date": due_date.isoformat(),
        "return_date": None,
        "fine": 0.0,
    }

    data_store.books[isbn]["available_copies"] -= 1
    data_store.members[member_id]["borrowed_books"].add(isbn)
    print(f"'{data_store.books[isbn]['title']}' issued to "
          f"{data_store.members[member_id]['name']}. Due date: {due_date}")


def return_book(isbn, member_id):
    # find the most recent still-open borrow record for this isbn/member pair
    matching_keys = [
        k for k in data_store.borrow_history
        if k[0] == isbn and k[1] == member_id
        and data_store.borrow_history[k]["return_date"] is None
    ]
    if not matching_keys:
        print("No active borrow record found for this book/member.")
        return

    key = sorted(matching_keys)[-1]
    record = data_store.borrow_history[key]

    return_date = datetime.date.today()
    due_date = datetime.date.fromisoformat(record["due_date"])
    fine = calculate_fine(due_date, return_date)

    record["return_date"] = return_date.isoformat()
    record["fine"] = fine

    data_store.books[isbn]["available_copies"] += 1
    data_store.members[member_id]["borrowed_books"].discard(isbn)

    if fine > 0:
        print(f"Book returned. Overdue by {(return_date - due_date).days} day(s). Fine: {fine}")
    else:
        print("Book returned on time. No fine.")
