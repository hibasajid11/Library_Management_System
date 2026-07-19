"""
main.py
-------
Entry point. Run: python main.py

Just wires together the other modules -- all the real logic lives in
book_manager, member_manager, borrow_manager, fine_calculator, and
report_generator.
"""

import book_manager
import member_manager
import borrow_manager
import report_generator
import file_handler


def print_menu():
    print("\n===== LIBRARY BOOK MANAGEMENT SYSTEM =====")
    print("1.  Add Book")
    print("2.  Search Book")
    print("3.  List All Books")
    print("4.  Register Member")
    print("5.  List All Members")
    print("6.  Borrow Book")
    print("7.  Return Book")
    print("8.  Availability Report")
    print("9.  Overdue Report")
    print("10. Member Borrow History")
    print("11. Save Data")
    print("0.  Exit")


def main():
    file_handler.load_all_data()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            isbn = input("ISBN: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            copies = input("Number of copies: ").strip()
            copies = int(copies) if copies.isdigit() else 1
            book_manager.add_book(isbn, title, author, copies)

        elif choice == "2":
            keyword = input("Enter title/author keyword: ").strip()
            results = book_manager.search_book(keyword)
            if results:
                for isbn, info in results:
                    print(f"{isbn} | {info['title']} by {info['author']} | "
                          f"{info['available_copies']}/{info['total_copies']} available")
            else:
                print("No matching books found.")

        elif choice == "3":
            for isbn, info in book_manager.list_books():
                print(f"{isbn} | {info['title']} by {info['author']} | "
                      f"{info['available_copies']}/{info['total_copies']} available")

        elif choice == "4":
            member_id = input("Member ID: ").strip()
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            member_manager.add_member(member_id, name, email)

        elif choice == "5":
            for member_id, info in member_manager.list_members():
                print(f"{member_id} | {info['name']} | {info['email']} | "
                      f"Borrowed: {list(info['borrowed_books'])}")

        elif choice == "6":
            isbn = input("ISBN of book to borrow: ").strip()
            member_id = input("Member ID: ").strip()
            borrow_manager.borrow_book(isbn, member_id)

        elif choice == "7":
            isbn = input("ISBN of book to return: ").strip()
            member_id = input("Member ID: ").strip()
            borrow_manager.return_book(isbn, member_id)

        elif choice == "8":
            report_generator.availability_report()

        elif choice == "9":
            report_generator.overdue_report()

        elif choice == "10":
            member_id = input("Member ID: ").strip()
            report_generator.member_history_report(member_id)

        elif choice == "11":
            file_handler.save_all_data()
            print("Data saved successfully.")

        elif choice == "0":
            file_handler.save_all_data()
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
