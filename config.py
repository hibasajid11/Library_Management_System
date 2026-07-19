"""
config.py
---------
Constants shared across the whole project. Keeping them in one place
means everyone on the team changes the same file instead of hunting
through every module.
"""

DATA_DIR = "data"
BOOKS_FILE = f"{DATA_DIR}/books.json"
MEMBERS_FILE = f"{DATA_DIR}/members.json"
HISTORY_FILE = f"{DATA_DIR}/borrow_history.json"

FINE_PER_DAY = 5          # currency units charged per day overdue
DEFAULT_BORROW_DAYS = 14  # how many days a book can be kept before it's due
