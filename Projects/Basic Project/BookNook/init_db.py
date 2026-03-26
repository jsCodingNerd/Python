import sqlite3

conn = sqlite3.connect('database.db')

conn.execute('''
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    status TEXT NOT NULL
)
''')

conn.close()

print("Database created successfully!")