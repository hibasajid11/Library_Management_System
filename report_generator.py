"""
report_generator.py
---------------------
All reporting functions: availability, overdue, member history.
Read-only — never modifies data_store.
"""

import datetime

import data_store
from fine_calculator import calculate_fine


def availability_report():
    print("\n--- Library Availability Report ---")
    print(f"{'ISBN':15}{'Title':25}{'Author':20}{'Available/Total'}")
    for isbn, info in data_store.books.items():
        print(f"{isbn:15}{info['title'][:24]:25}{info['author'][:19]:20}"
              f"{info['available_copies']}/{info['total_copies']}")


def overdue_report():
    print("\n--- Overdue Books Report ---")
    today = datetime.date.today()
    found = False
    for (isbn, member_id, borrow_date), record in data_store.borrow_history.items():
        if record["return_date"] is None:
            due_date = datetime.date.fromisoformat(record["due_date"])
            if today > due_date:
                found = True
                days_late = (today - due_date).days
                fine = calculate_fine(due_date, today)
                title = data_store.books.get(isbn, {}).get("title", "Unknown")
                name = data_store.members.get(member_id, {}).get("name", "Unknown")
                print(f"'{title}' borrowed by {name} - {days_late} day(s) late - current fine: {fine}")
    if not found:
        print("No overdue books.")


def member_history_report(member_id):
    print(f"\n--- Borrow History for Member {member_id} ---")
    found = False
    for (isbn, mid, borrow_date), record in data_store.borrow_history.items():
        if mid == member_id:
            found = True
            title = data_store.books.get(isbn, {}).get("title", "Unknown")
            status = "Returned" if record["return_date"] else "Not Returned"
            print(f"{title} | Borrowed: {borrow_date} | Due: {record['due_date']} | "
                  f"Status: {status} | Fine: {record['fine']}")
    if not found:
        print("No borrow history found for this member.")
