
from database import get_db
from datetime import date, timedelta


def add_book(title, author, isbn, copies):
    if copies <= 0:
        raise ValueError("Copies must be greater than zero.")

    with get_db() as conn:
        conn.execute("""
            INSERT INTO books
            (title, author, isbn, total_copies, available_copies)
            VALUES (?, ?, ?, ?, ?)
        """, (title, author, isbn, copies, copies))


def view_books():
    with get_db() as conn:
        return conn.execute(
            "SELECT * FROM books ORDER BY title"
        ).fetchall()


def search_books(keyword):
    with get_db() as conn:
        return conn.execute("""
            SELECT * FROM books
            WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()


def add_member(name, email, phone):
    with get_db() as conn:
        conn.execute("""
            INSERT INTO members (name, email, phone)
            VALUES (?, ?, ?)
        """, (name, email, phone))


def view_members():
    with get_db() as conn:
        return conn.execute(
            "SELECT * FROM members ORDER BY name"
        ).fetchall()


def issue_book(book_id, member_id):
    today = date.today()
    due_date = today + timedelta(days=14)

    with get_db() as conn:
        book = conn.execute(
            "SELECT * FROM books WHERE book_id = ?",
            (book_id,)
        ).fetchone()

        member = conn.execute(
            "SELECT * FROM members WHERE member_id = ?",
            (member_id,)
        ).fetchone()

        if not book:
            raise ValueError("Book not found.")

        if not member:
            raise ValueError("Member not found.")

        if book["available_copies"] <= 0:
            raise ValueError("No available copies.")

        conn.execute("""
            INSERT INTO transactions
            (book_id, member_id, issue_date, due_date)
            VALUES (?, ?, ?, ?)
        """, (book_id, member_id, today.isoformat(),
              due_date.isoformat()))

        conn.execute("""
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE book_id = ?
        """, (book_id,))


def return_book(transaction_id):
    with get_db() as conn:
        transaction = conn.execute("""
            SELECT * FROM transactions
            WHERE transaction_id = ? AND return_date IS NULL
        """, (transaction_id,)).fetchone()

        if not transaction:
            raise ValueError("Active transaction not found.")

        conn.execute("""
            UPDATE transactions
            SET return_date = ?
            WHERE transaction_id = ?
        """, (date.today().isoformat(), transaction_id))

        conn.execute("""
            UPDATE books
            SET available_copies = available_copies + 1
            WHERE book_id = ?
        """, (transaction["book_id"],))


def view_active_issues():
    with get_db() as conn:
        return conn.execute("""
            SELECT
                t.transaction_id,
                b.title,
                m.name,
                t.issue_date,
                t.due_date
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.return_date IS NULL
            ORDER BY t.due_date
        """).fetchall()
