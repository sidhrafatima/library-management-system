
from database import initialize_database
from library import (
    add_book,
    view_books,
    search_books,
    add_member,
    view_members,
    issue_book,
    return_book,
    view_active_issues
)


def display_books():
    books = view_books()

    print("\n--- BOOK INVENTORY ---")

    if not books:
        print("No books available.")
        return

    for book in books:
        print(
            f'ID: {book["book_id"]} | '
            f'Title: {book["title"]} | '
            f'Author: {book["author"]} | '
            f'ISBN: {book["isbn"]} | '
            f'Available: {book["available_copies"]}/{book["total_copies"]}'
        )


def display_members():
    members = view_members()

    print("\n--- REGISTERED MEMBERS ---")

    if not members:
        print("No members registered.")
        return

    for member in members:
        print(
            f'ID: {member["member_id"]} | '
            f'Name: {member["name"]} | '
            f'Email: {member["email"]} | '
            f'Phone: {member["phone"]}'
        )


def display_active_issues():
    issues = view_active_issues()

    print("\n--- ACTIVE ISSUES ---")

    if not issues:
        print("No active issues.")
        return

    for issue in issues:
        print(
            f'Transaction ID: {issue["transaction_id"]} | '
            f'Book: {issue["title"]} | '
            f'Member: {issue["name"]} | '
            f'Issued: {issue["issue_date"]} | '
            f'Due: {issue["due_date"]}'
        )


def main():
    initialize_database()

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Books")
        print("4. Register Member")
        print("5. View Members")
        print("6. Issue Book")
        print("7. Return Book")
        print("8. View Active Issues")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Book title: ").strip()
                author = input("Author: ").strip()
                isbn = input("ISBN: ").strip()
                copies = int(input("Number of copies: "))

                add_book(title, author, isbn, copies)
                print("Book added successfully!")

            elif choice == "2":
                display_books()

            elif choice == "3":
                keyword = input("Enter title, author or ISBN: ")
                results = search_books(keyword)

                print("\n--- SEARCH RESULTS ---")

                if not results:
                    print("No matching books found.")

                for book in results:
                    print(
                        f'ID: {book["book_id"]} | '
                        f'{book["title"]} | {book["author"]} | '
                        f'Available: {book["available_copies"]}'
                    )

            elif choice == "4":
                name = input("Member name: ").strip()
                email = input("Email: ").strip()
                phone = input("Phone: ").strip()

                add_member(name, email, phone)
                print("Member registered successfully!")

            elif choice == "5":
                display_members()

            elif choice == "6":
                display_books()
                book_id = int(input("Enter book ID: "))

                display_members()
                member_id = int(input("Enter member ID: "))

                issue_book(book_id, member_id)
                print("Book issued successfully! Due in 14 days.")

            elif choice == "7":
                display_active_issues()
                transaction_id = int(
                    input("Enter transaction ID to return: ")
                )

                return_book(transaction_id)
                print("Book returned successfully!")

            elif choice == "8":
                display_active_issues()

            elif choice == "9":
                print("Thank you for using the Library Management System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Error:", error)

        except Exception as error:
            print("Something went wrong:", error)


if __name__ == "__main__":
    main()
S