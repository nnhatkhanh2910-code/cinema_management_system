# ================================
# File: reports.py
# Reporting & Statistics
# ================================

from db_connection import get_connection
from tabulate import tabulate

def report_all_screenings():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vw_AvailableSeats")
    rows = cursor.fetchall()
    print("\n📊 ALL SCREENINGS REPORT:")
    print(tabulate(rows,
        headers=["ID","Movie","Room","Date",
                 "Time","Capacity","Sold","Available Seats"],
        tablefmt="grid"))
    cursor.close()
    conn.close()

def report_occupancy():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            s.ScreeningID,
            m.MovieTitle,
            r.RoomName,
            s.ScreeningDate,
            fn_TotalTickets(s.ScreeningID)  AS TotalSold,
            fn_OccupancyRate(s.ScreeningID) AS OccupancyRate
        FROM Screenings s
        JOIN Movies m      ON s.MovieID = m.MovieID
        JOIN CinemaRooms r ON s.RoomID  = r.RoomID
        ORDER BY OccupancyRate DESC
    """)
    rows = cursor.fetchall()
    print("\n📊 OCCUPANCY RATE REPORT:")
    print(tabulate(rows,
        headers=["ID","Movie","Room","Date","Tickets Sold","Occupancy Rate (%)"],
        tablefmt="grid"))
    cursor.close()
    conn.close()

def report_today():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vw_TodayScreenings")
    rows = cursor.fetchall()
    if rows:
        print("\n📊 TODAY'S SCREENINGS:")
        print(tabulate(rows,
            headers=["ID","Movie","Room","Date",
                     "Time","Capacity","Sold","Available Seats"],
            tablefmt="grid"))
    else:
        print("\n⚠️ No screenings available today!")
    cursor.close()
    conn.close()