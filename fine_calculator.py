"""
fine_calculator.py
-------------------
Just one job: work out how much fine is owed, using date arithmetic.
Kept separate so whoever owns "fines" in the group only touches this file.
"""

from config import FINE_PER_DAY


def calculate_fine(due_date, return_date):
    """
    due_date, return_date : datetime.date objects
    Returns the fine amount (0 if returned on time or early).
    """
    overdue_days = (return_date - due_date).days
    if overdue_days > 0:
        return overdue_days * FINE_PER_DAY
    return 0.0
