# ================================
# File: rooms.py
# Cinema Room Management
# ================================

from db_connection import get_connection
from tabulate import tabulate

def list_rooms():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM CinemaRooms")
    rows = cursor.fetchall()
    print("\n🏠 CINEMA ROOM LIST:")
    print(tabulate(rows,
        headers=["ID", "Room Name", "Capacity"],
        tablefmt="grid"))
    cursor.close()
    conn.close()

def add_room():
    print("\n➕ ADD NEW ROOM")
    name     = input("Room name: ")
    capacity = int(input("Capacity: "))

    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO CinemaRooms (RoomName, Capacity) VALUES (%s, %s)",
        (name, capacity)
    )
    conn.commit()
    print(f"✅ Room '{name}' added successfully!")
    cursor.close()
    conn.close()