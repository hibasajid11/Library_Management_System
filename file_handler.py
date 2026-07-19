"""
file_handler.py
----------------
Everything related to reading/writing files.
Two layers:
  1. save_json / load_json   -> generic helpers for any JSON file
  2. load_all_data / save_all_data -> know how to convert data_store's
     sets and tuple-keys into JSON-friendly form and back
"""

import json
import os

import data_store
from config import BOOKS_FILE, MEMBERS_FILE, HISTORY_FILE


# ---------------------------------------------------------------------
# Generic JSON helpers
# ---------------------------------------------------------------------
def save_json(filepath, data):
    folder = os.path.dirname(filepath)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)


def load_json(filepath, default=None):
    if default is None:
        default = {}
    if not os.path.exists(filepath):
        return default
    with open(filepath, "r") as f:
        content = f.read().strip()
        if not content:
            return default
        return json.loads(content)


# ---------------------------------------------------------------------
# Whole-project load/save
# ---------------------------------------------------------------------
def load_all_data():
    """Load books, members, borrow_history from disk into data_store."""
    data_store.books = load_json(BOOKS_FILE, {})
    data_store.isbn_set = set(data_store.books.keys())

    raw_members = load_json(MEMBERS_FILE, {})
    data_store.members = {}
    for member_id, info in raw_members.items():
        info = dict(info)
        info["borrowed_books"] = set(info.get("borrowed_books", []))
        data_store.members[member_id] = info

    raw_history = load_json(HISTORY_FILE, {})
    data_store.borrow_history = {}
    for key_str, record in raw_history.items():
        # tuple keys can't be stored in JSON directly, so they were saved
        # as "isbn||member_id||borrow_date" strings -> convert back to tuple
        isbn, member_id, borrow_date = key_str.split("||")
        data_store.borrow_history[(isbn, member_id, borrow_date)] = record


def save_all_data():
    """Persist data_store's current state back to the JSON files."""
    save_json(BOOKS_FILE, data_store.books)

    serializable_members = {}
    for member_id, info in data_store.members.items():
        info_copy = dict(info)
        info_copy["borrowed_books"] = list(info["borrowed_books"])
        serializable_members[member_id] = info_copy
    save_json(MEMBERS_FILE, serializable_members)

    serializable_history = {}
    for (isbn, member_id, borrow_date), record in data_store.borrow_history.items():
        key_str = f"{isbn}||{member_id}||{borrow_date}"
        serializable_history[key_str] = record
    save_json(HISTORY_FILE, serializable_history)
