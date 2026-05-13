# ================================
# File: screenings.py
# Screening Schedule Management
# ================================

from db_connection import get_connection
from tabulate import tabulate

def list_screenings():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.ScreeningID, m.MovieTitle, r.RoomName,
               s.ScreeningDate, s.ScreeningTime
        FROM Screenings s
        JOIN Movies m      ON s.MovieID = m.MovieID
        JOIN CinemaRooms r ON s.RoomID  = r.RoomID
        ORDER BY s.ScreeningDate, s.ScreeningTime
    """)
    rows = cursor.fetchall()
    print("\n📅 SCREENING SCHEDULE LIST:")
    print(tabulate(rows,
        headers=["ID","Movie","Room","Date","Time"],
        tablefmt="grid"))
    cursor.close()
    conn.close()

def add_screening():
    from movies import list_movies
    from rooms  import list_rooms

    list_movies()
    movie_id = int(input("\nEnter MovieID: "))

    list_rooms()
    room_id  = int(input("\nEnter RoomID: "))

    date = input("Screening Date (YYYY-MM-DD): ")
    time = input("Screening Time (HH:MM:SS): ")

    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO Screenings
           (MovieID, RoomID, ScreeningDate, ScreeningTime)
           VALUES (%s, %s, %s, %s)""",
        (movie_id, room_id, date, time)
    )
    conn.commit()
    print(f"✅ Screening schedule added successfully!")
    cursor.close()
    conn.close()