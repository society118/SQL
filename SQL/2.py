import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS songs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    song_title TEXT,
    artist TEXT,
    release_year INTEGER
)
""")

cursor.execute("""
INSERT INTO songs (song_title, artist, release_year)
VALUES ("The Love I Lost", "Fried By Fluoride", 2023)
""")

cursor.execute("""
INSERT INTO songs (song_title, artist, release_year)
VALUES ("Hide II (Rain)", "closemymind", 2025)
""")

cursor.execute("""
INSERT INTO songs (song_title, artist, release_year)
VALUES ("we not like you", "Nettspend", 2023)
""")
conn.commit()
cursor.execute("SELECT * FROM songs")
print(cursor.fetchall())

conn.close()
