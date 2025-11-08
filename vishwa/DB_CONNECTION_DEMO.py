import sqlite3
try:
    connection = sqlite3.connect("vishwa2_db.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM books")
    print("books in ")