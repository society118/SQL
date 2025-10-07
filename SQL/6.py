import sqlite3

conn =sqlite3.connect("file.db")
cursor =conn.cursor()
cursor.execute("""

CREATE TABLE IF NOT EXISTS favorites(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT ,
    genre TEXT ,
    release_year INTEGER,
    rating REAL,
    comments TEXT
    )
""")

cursor.execute("""
INSERT INTO favorites (title, genre, release_year, rating, comments)
VALUES 
('Breaking Bad', 'Кримінальна драма', 2008, 9.5, 'Say my name... — Heisenberg. Ідеальний серіал для тих, хто любить хімію, вибухи й драму.'),
('1984', 'Антиутопія', 1949, 8.5, 'Книга, яка доводить, що Великий Брат не просто стежить, а ще й читає твої думки... особливо, якщо ти не читаєш.'),
('Дюна', 'Фантастика', 2021, 8.2, 'Пісок. Багато піску. Але це найепічніший пісок, який ти коли-небудь бачив!')
""")

cursor.execute("""
SELECT * FROM favorites
WHERE genre ="Фантастика"
""")

cursor.execute("""
SELECT * FROM favorites
WHERE release_year > 2010
""")

cursor.execute("""
SELECT * FROM favorites
WHERE rating > 8.5

""")

cursor.execute("""
SELECT * FROM favorites
WHERE comments LIKE "%сцена%"
""")

conn.commit()
conn.close()
