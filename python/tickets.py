# ================================
# File: tickets.py
# Ticket management
# ================================

from db_connection import get_connection
from tabulate import tabulate
import mysql.connector


# ================================
# LIST TICKETS
# ================================
def list_tickets():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT t.TicketID, c.CustomerName, m.MovieTitle,
                   r.RoomName, s.ScreeningDate,
                   s.ScreeningTime, t.SeatNumber
            FROM Tickets t
            JOIN Customers  c ON t.CustomerID  = c.CustomerID
            JOIN Screenings s ON t.ScreeningID = s.ScreeningID
            JOIN Movies     m ON s.MovieID     = m.MovieID
            JOIN CinemaRooms r ON s.RoomID     = r.RoomID
            ORDER BY t.TicketID
        """)

        rows = cursor.fetchall()

        print("\n🎟️ TICKET LIST:")
        print(tabulate(
            rows,
            headers=[
                "TicketID", "Customer",
                "Movie", "Room",
                "Date", "Time", "Seat"
            ],
            tablefmt="grid"
        ))

    except mysql.connector.Error as err:
        print("\n❌ DATABASE ERROR:")
        print(err)

    finally:
        cursor.close()
        conn.close()


# ================================
# BOOK TICKET
# ================================
def book_ticket():

    print("\n🎟️ BOOK NEW TICKET")

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    try:

        # Show screenings
        cursor.execute("""
            SELECT s.ScreeningID, m.MovieTitle, r.RoomName,
                   s.ScreeningDate, s.ScreeningTime,
                   (r.Capacity - COUNT(t.TicketID)) AS SeatsLeft
            FROM Screenings s
            JOIN Movies m ON s.MovieID = m.MovieID
            JOIN CinemaRooms r ON s.RoomID = r.RoomID
            LEFT JOIN Tickets t
                ON s.ScreeningID = t.ScreeningID
            GROUP BY s.ScreeningID, m.MovieTitle,
                     r.RoomName, s.ScreeningDate,
                     s.ScreeningTime, r.Capacity
        """)

        rows = cursor.fetchall()

        print(tabulate(
            rows,
            headers=["ID", "Movie", "Room", "Date", "Time", "Seats Left"],
            tablefmt="grid"
        ))

        screening_id = int(input("\nEnter ScreeningID: "))
        customer_id  = int(input("Enter CustomerID: "))
        seat_number  = input("Enter Seat Number (e.g. A01): ")

        # CALL PROCEDURE (3 parameters ONLY)
        cursor.callproc(
            'sp_BookTicket',
            [customer_id, screening_id, seat_number]
        )

        conn.commit()

        print("\n✅ Ticket booked successfully!")

    except mysql.connector.Error as err:

        print("\n❌ DATABASE ERROR:")
        print(err)

        conn.rollback()

    finally:
        cursor.close()
        conn.close()

def cancel_ticket():

    print("\n❌ CANCEL TICKET")

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    try:

        ticket_id = int(input("Enter TicketID to cancel: "))

        cursor.execute(
            "DELETE FROM Tickets WHERE TicketID = %s",
            (ticket_id,)
        )

        conn.commit()

        print("\n✅ Ticket cancelled successfully!")

    except mysql.connector.Error as err:

        print("\n❌ DATABASE ERROR:")
        print(err)

        conn.rollback()

    finally:
        cursor.close()
        conn.close()