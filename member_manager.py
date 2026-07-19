"""
member_manager.py
------------------
All functions related to managing library members.
Works directly on data_store.members.
"""

import data_store


def add_member(member_id, name, email):
    if member_id in data_store.members:
        print("Member ID already exists.")
        return
    data_store.members[member_id] = {
        "name": name,
        "email": email,
        "borrowed_books": set(),
    }
    print(f"Member '{name}' registered with ID {member_id}.")


def list_members():
    return list(data_store.members.items())
