-- ================================
-- File: 03_indexes_views.sql
-- ================================

USE CinemaDB;

-- ================================
-- INDEXES
-- ================================

-- Tăng tốc tìm kiếm theo tên phim
CREATE INDEX idx_movie_title
    ON Movies(MovieTitle);

-- Tăng tốc tìm kiếm theo ngày chiếu
CREATE INDEX idx_screening_date
    ON Screenings(ScreeningDate);

-- Tăng tốc tìm kiếm phim trong lịch chiếu
CREATE INDEX idx_screening_movie
    ON Screenings(MovieID);

-- Tăng tốc tìm kiếm phòng trong lịch chiếu
CREATE INDEX idx_screening_room
    ON Screenings(RoomID);

-- ================================
-- VIEWS
-- ================================

-- View 1: Lịch chiếu hôm nay
CREATE OR REPLACE VIEW vw_TodayScreenings AS
SELECT
    s.ScreeningID,
    m.MovieTitle,
    r.RoomName,
    s.ScreeningDate,
    s.ScreeningTime,
    r.Capacity,
    COUNT(t.TicketID)                   AS TicketsSold,
    (r.Capacity - COUNT(t.TicketID))    AS SeatsAvailable
FROM Screenings s
JOIN Movies m       ON s.MovieID = m.MovieID
JOIN CinemaRooms r  ON s.RoomID  = r.RoomID
LEFT JOIN Tickets t ON s.ScreeningID = t.ScreeningID
WHERE s.ScreeningDate = CURDATE()
GROUP BY s.ScreeningID, m.MovieTitle, r.RoomName,
         s.ScreeningDate, s.ScreeningTime, r.Capacity;

-- View 2: Tất cả suất chiếu và số ghế còn trống
CREATE OR REPLACE VIEW vw_AvailableSeats AS
SELECT
    s.ScreeningID,
    m.MovieTitle,
    r.RoomName,
    s.ScreeningDate,
    s.ScreeningTime,
    r.Capacity,
    COUNT(t.TicketID)                   AS TicketsSold,
    (r.Capacity - COUNT(t.TicketID))    AS SeatsAvailable
FROM Screenings s
JOIN Movies m       ON s.MovieID = m.MovieID
JOIN CinemaRooms r  ON s.RoomID  = r.RoomID
LEFT JOIN Tickets t ON s.ScreeningID = t.ScreeningID
GROUP BY s.ScreeningID, m.MovieTitle, r.RoomName,
         s.ScreeningDate, s.ScreeningTime, r.Capacity;

-- View 3: Doanh thu theo từng suất chiếu
CREATE OR REPLACE VIEW vw_ScreeningRevenue AS
SELECT
    s.ScreeningID,
    m.MovieTitle,
    r.RoomName,
    s.ScreeningDate,
    s.ScreeningTime,
    COUNT(t.TicketID) AS TotalTicketsSold
FROM Screenings s
JOIN Movies m       ON s.MovieID = m.MovieID
JOIN CinemaRooms r  ON s.RoomID  = r.RoomID
LEFT JOIN Tickets t ON s.ScreeningID = t.ScreeningID
GROUP BY s.ScreeningID, m.MovieTitle, r.RoomName,
         s.ScreeningDate, s.ScreeningTime;