# ================================
# File: movies.py
# Movie Management
# ================================

from db_connection import get_connection
from tabulate import tabulate

def list_movies():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Movies")
    rows = cursor.fetchall()

    print("\n🎬 MOVIE LIST:")
    print(tabulate(
        rows,
        headers=["ID", "Movie Title", "Genre", "Duration (Minutes)"],
        tablefmt="grid"
    ))

    cursor.close()
    conn.close()

def add_movie():
    print("\n➕ ADD NEW MOVIE")

    title = input("Movie title: ")
    genre = input("Genre: ")
    duration = int(input("Duration (minutes): "))

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO Movies (MovieTitle, Genre, DurationMinutes) VALUES (%s, %s, %s)",
        (title, genre, duration)
    )

    conn.commit()

    print(f"✅ Movie '{title}' added successfully!")

    cursor.close()
    conn.close()

def update_movie():
    list_movies()

    print("\n✏️ UPDATE MOVIE")

    movie_id = int(input("Enter MovieID to update: "))
    title = input("New movie title: ")
    genre = input("New genre: ")
    duration = int(input("New duration (minutes): "))

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    cursor.execute(
        """UPDATE Movies
           SET MovieTitle=%s, Genre=%s, DurationMinutes=%s
           WHERE MovieID=%s""",
        (title, genre, duration, movie_id)
    )

    conn.commit()

    print(f"✅ Movie ID {movie_id} updated successfully!")

    cursor.close()
    conn.close()

def delete_movie():
    list_movies()

    print("\n🗑️ DELETE MOVIE")

    movie_id = int(input("Enter MovieID to delete: "))

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM Movies WHERE MovieID=%s",
        (movie_id,)
    )

    conn.commit()

    print(f"✅ Movie ID {movie_id} deleted successfully!")

    cursor.close()
    conn.close()