"""
data_store.py
-------------
The shared "database" for the whole program. Every other module imports
these variables and reads/modifies them directly. Keeping the data in
ONE place (instead of each module having its own copy) is what lets
book_manager, member_manager, borrow_manager etc. all stay in sync.

Data structures required by the assignment:
- books           : dict  -> isbn : {title, author, total_copies, available_copies}
- isbn_set        : set   -> enforces unique ISBNs
- members         : dict  -> member_id : {name, email, borrowed_books(set)}
- borrow_history  : dict  -> tuple key (isbn, member_id, borrow_date) : record dict
"""

books = {}
isbn_set = set()
members = {}
borrow_history = {}
