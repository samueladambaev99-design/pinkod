from db.connection import get_connection

class Libraryservice:
    @staticmethod
    def add_book(title, genre, author):
        conn = get_connection()
        cur = conn.cursor()
        cursor.execute("INSERT INTO books (title, genre, author) VALUES (?, ?, ?)", (title, genre, author))
        conn.commit()
        conn.close()

    @staticmethod
    def list_books():
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("SELECT * FROM books")
         books = cur.fetchall()
         conn.close()
         return books

    @staticmethod
    def borrow_book(book_id, reader_id = None):
         conn = get_connection()
         cur = conn.cursor()
         cur.execute("UPDATE books is_borrowed = 1 WHERE id = ?", (book_id, reader_id))
         conn.commit()
         conn.close()

    @staticmethod
    def return_book(book_id, reader_id = None):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE books is_borrowed = 0 WHERE id = ?", (book_id, reader_id))
        conn.commit()
