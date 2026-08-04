"""
Exercise: Build Your Own Database
Module 3 | Lesson 1 | ~30 min

Objective:
  Connect to a SQLite database, create two related tables,
  insert sample data, and query across them with a JOIN.
"""

import sqlite3


# ── Database setup ────────────────────────────────────────────────────────────
# Creates a real database file named music.db in the project folder.
conn = sqlite3.connect("music.db")

# Turn on foreign key enforcement.
conn.execute("PRAGMA foreign_keys = ON")

# Lets us access columns by name, such as row["title"].
conn.row_factory = sqlite3.Row


# ── Create tables ─────────────────────────────────────────────────────────────

def create_tables(conn: sqlite3.Connection) -> None:
    """
    Create the artists and albums tables.
    """

    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS artists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            genre TEXT
        );

        CREATE TABLE IF NOT EXISTS albums (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            year INTEGER,
            artist_id INTEGER NOT NULL,
            FOREIGN KEY (artist_id) REFERENCES artists(id)
        );
        """
    )


# ── Insert sample data ────────────────────────────────────────────────────────

def insert_data(conn: sqlite3.Connection) -> None:
    """
    Insert at least 3 artists and 5 albums.
    """

    artists = [
        ("The Beatles", "Rock"),
        ("David Bowie", "Rock"),
        ("Adele", "Pop"),
    ]

    conn.executemany(
        """
        INSERT INTO artists (name, genre)
        VALUES (?, ?)
        """,
        artists,
    )

    # Retrieve artist IDs after insertion.
    artist_rows = conn.execute(
        "SELECT id, name FROM artists"
    ).fetchall()

    artist_ids = {
        row["name"]: row["id"]
        for row in artist_rows
    }

    albums = [
        ("Abbey Road", 1969, artist_ids["The Beatles"]),
        ("Revolver", 1966, artist_ids["The Beatles"]),
        ("The Rise and Fall of Ziggy Stardust", 1972, artist_ids["David Bowie"]),
        ("Heroes", 1977, artist_ids["David Bowie"]),
        ("21", 2011, artist_ids["Adele"]),
        ("25", 2015, artist_ids["Adele"]),
    ]

    conn.executemany(
        """
        INSERT INTO albums (title, year, artist_id)
        VALUES (?, ?, ?)
        """,
        albums,
    )

    conn.commit()


# ── Query data ────────────────────────────────────────────────────────────────

def query_albums(conn: sqlite3.Connection) -> list:
    """
    Return all albums with their artist names.
    """

    cursor = conn.execute(
        """
        SELECT
            albums.title,
            albums.year,
            artists.name
        FROM albums
        JOIN artists
            ON albums.artist_id = artists.id
        ORDER BY artists.name, albums.year
        """
    )

    return cursor.fetchall()


# ── Run program ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    create_tables(conn)
    insert_data(conn)

    results = query_albums(conn)

    print("Albums by artist:")

    for row in results:
        print(
            f"  {row['name']} — "
            f"{row['title']} ({row['year']})"
        )

    conn.close()