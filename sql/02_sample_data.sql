-- ================================
-- CINEMA MANAGEMENT SYSTEM
-- File: 02_sample_data.sql
-- ================================

USE CinemaDB;

-- ================================
-- DỮ LIỆU BẢNG Movies (10 dòng)
-- ================================
INSERT INTO Movies (MovieTitle, Genre, DurationMinutes) VALUES
('Avengers: Endgame',         'Action',      181),
('The Lion King',             'Animation',   118),
('Inception',                 'Sci-Fi',      148),
('Titanic',                   'Romance',     195),
('The Dark Knight',           'Action',      152),
('Interstellar',              'Sci-Fi',      169),
('Frozen II',                 'Animation',   103),
('Joker',                     'Drama',       122),
('Parasite',                  'Thriller',    132),
('Spider-Man: No Way Home',   'Action',      148);

-- ================================
-- DỮ LIỆU BẢNG CinemaRooms (5 dòng)
-- ================================
INSERT INTO CinemaRooms (RoomName, Capacity) VALUES
('Room A', 100),
('Room B', 80),
('Room C', 120),
('Room D', 60),
('Room E', 150);

-- ================================
-- DỮ LIỆU BẢNG Screenings (10 dòng)
-- ================================
INSERT INTO Screenings (MovieID, RoomID, ScreeningDate, ScreeningTime) VALUES
(1,  1, '2025-06-01', '09:00:00'),
(2,  2, '2025-06-01', '11:00:00'),
(3,  3, '2025-06-01', '13:00:00'),
(4,  4, '2025-06-01', '15:00:00'),
(5,  5, '2025-06-01', '17:00:00'),
(6,  1, '2025-06-02', '10:00:00'),
(7,  2, '2025-06-02', '12:00:00'),
(8,  3, '2025-06-02', '14:00:00'),
(9,  4, '2025-06-02', '16:00:00'),
(10, 5, '2025-06-02', '18:00:00');

-- ================================
-- DỮ LIỆU BẢNG Customers (10 dòng)
-- ================================
INSERT INTO Customers (CustomerName, PhoneNumber) VALUES
('Nguyen Van An',    '0901234561'),
('Tran Thi Bich',    '0901234562'),
('Le Van Cuong',     '0901234563'),
('Pham Thi Dung',    '0901234564'),
('Hoang Van Em',     '0901234565'),
('Nguyen Thi Phuong','0901234566'),
('Bui Van Giang',    '0901234567'),
('Do Thi Hoa',       '0901234568'),
('Vo Van Hung',      '0901234569'),
('Dang Thi Lan',     '0901234570');

-- ================================
-- DỮ LIỆU BẢNG Tickets (10 dòng)
-- ================================
INSERT INTO Tickets (CustomerID, ScreeningID, SeatNumber) VALUES
(1,  1,  'A01'),
(2,  1,  'A02'),
(3,  2,  'B01'),
(4,  3,  'C01'),
(5,  4,  'D01'),
(6,  5,  'E01'),
(7,  6,  'A03'),
(8,  7,  'B02'),
(9,  8,  'C02'),
(10, 9,  'D02');