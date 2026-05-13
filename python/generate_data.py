# ================================
# File: generate_data.py
# Tạo 510 dòng sample data
# ================================

import mysql.connector
from config import DB_CONFIG

conn = mysql.connector.connect(**DB_CONFIG)
cursor = conn.cursor()

cursor.execute("USE CinemaDB")

# Xóa dữ liệu cũ
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
cursor.execute("TRUNCATE TABLE Tickets")
cursor.execute("TRUNCATE TABLE Screenings")
cursor.execute("TRUNCATE TABLE Movies")
cursor.execute("TRUNCATE TABLE CinemaRooms")
cursor.execute("TRUNCATE TABLE Customers")
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

# ================================
# 510 dòng Movies
# ================================
genres = ['Action','Animation','Sci-Fi','Romance',
          'Thriller','Drama','Comedy','Horror',
          'Fantasy','Adventure']

movies = []
movie_names = [
    'Avengers','Inception','Titanic','Joker','Parasite',
    'Interstellar','The Matrix','Frozen','Batman','Spider-Man',
    'Iron Man','Thor','Hulk','Ant-Man','Doctor Strange',
    'Black Panther','Captain America','Guardians','Shazam','Aquaman'
]

for i in range(510):
    title    = f"{movie_names[i % len(movie_names)]} {i+1}"
    genre    = genres[i % len(genres)]
    duration = 90 + (i % 90)
    movies.append((title, genre, duration))

cursor.executemany(
    "INSERT INTO Movies (MovieTitle, Genre, DurationMinutes) VALUES (%s, %s, %s)",
    movies
)
print(f"✅ Đã thêm {len(movies)} dòng vào Movies")

# ================================
# 510 dòng CinemaRooms
# ================================
rooms = []
for i in range(510):
    name     = f"Room {i+1}"
    capacity = 50 + (i % 150)
    rooms.append((name, capacity))

cursor.executemany(
    "INSERT INTO CinemaRooms (RoomName, Capacity) VALUES (%s, %s)",
    rooms
)
print(f"✅ Đã thêm {len(rooms)} dòng vào CinemaRooms")

# ================================
# 510 dòng Customers
# ================================
first_names = ['Nguyen','Tran','Le','Pham','Hoang',
               'Bui','Do','Vo','Dang','Dinh']
last_names  = ['An','Binh','Cuong','Dung','Em',
               'Phuong','Giang','Hoa','Hung','Lan']

customers = []
for i in range(510):
    name  = f"{first_names[i % len(first_names)]} Van {last_names[i % len(last_names)]} {i+1}"
    phone = f"09{str(i+1).zfill(8)}"
    customers.append((name, phone))

cursor.executemany(
    "INSERT INTO Customers (CustomerName, PhoneNumber) VALUES (%s, %s)",
    customers
)
print(f"✅ Đã thêm {len(customers)} dòng vào Customers")

# ================================
# 510 dòng Screenings
# ================================
from datetime import date, timedelta

screenings = []
start_date = date(2025, 1, 1)
times      = ['09:00:00','11:00:00','13:00:00',
              '15:00:00','17:00:00','19:00:00']

for i in range(510):
    movie_id       = (i % 510) + 1
    room_id        = (i % 510) + 1
    screening_date = start_date + timedelta(days=i % 180)
    screening_time = times[i % len(times)]
    screenings.append((movie_id, room_id,
                       screening_date, screening_time))

cursor.executemany(
    """INSERT INTO Screenings
       (MovieID, RoomID, ScreeningDate, ScreeningTime)
       VALUES (%s, %s, %s, %s)""",
    screenings
)
print(f"✅ Đã thêm {len(screenings)} dòng vào Screenings")

# ================================
# 510 dòng Tickets
# ================================
tickets = []
seat_rows = ['A','B','C','D','E','F','G','H','I','J']

for i in range(510):
    customer_id  = (i % 510) + 1
    screening_id = (i % 510) + 1
    row          = seat_rows[i % len(seat_rows)]
    seat_number  = f"{row}{str((i % 50) + 1).zfill(2)}"
    tickets.append((customer_id, screening_id, seat_number))

cursor.executemany(
    """INSERT INTO Tickets
       (CustomerID, ScreeningID, SeatNumber)
       VALUES (%s, %s, %s)""",
    tickets
)
print(f"✅ Đã thêm {len(tickets)} dòng vào Tickets")

# ================================
# Commit và kiểm tra
# ================================
conn.commit()

print("\n📊 KIỂM TRA SỐ DÒNG:")
for table in ['Movies','CinemaRooms','Customers',
              'Screenings','Tickets']:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"  {table}: {count} dòng")

cursor.close()
conn.close()
print("\n✅ HOÀN THÀNH!")