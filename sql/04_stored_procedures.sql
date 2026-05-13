-- ================================
-- File: 04_stored_procedures.sql
-- ================================

USE CinemaDB;

DELIMITER $$

-- ================================
-- SP 1: Đặt vé
-- ================================
CREATE PROCEDURE sp_BookTicket(
    IN  p_CustomerID  INT,
    IN  p_ScreeningID INT,
    IN  p_SeatNumber  VARCHAR(10),
    OUT p_Result      VARCHAR(100)
)
BEGIN
    DECLARE v_Capacity    INT;
    DECLARE v_SoldTickets INT;

    -- Kiểm tra ghế đã đặt chưa
    IF EXISTS (
        SELECT 1 FROM Tickets
        WHERE ScreeningID = p_ScreeningID
          AND SeatNumber  = p_SeatNumber
    ) THEN
        SET p_Result = 'ERROR: Seat already booked!';

    ELSE
        -- Lấy sức chứa phòng
        SELECT r.Capacity INTO v_Capacity
        FROM Screenings s
        JOIN CinemaRooms r ON s.RoomID = r.RoomID
        WHERE s.ScreeningID = p_ScreeningID;

        -- Đếm vé đã bán
        SELECT COUNT(*) INTO v_SoldTickets
        FROM Tickets
        WHERE ScreeningID = p_ScreeningID;

        -- Kiểm tra còn ghế không
        IF v_SoldTickets >= v_Capacity THEN
            SET p_Result = 'ERROR: Room is fully booked!';
        ELSE
            INSERT INTO Tickets (CustomerID, ScreeningID, SeatNumber)
            VALUES (p_CustomerID, p_ScreeningID, p_SeatNumber);
            SET p_Result = 'SUCCESS: Ticket booked successfully!';
        END IF;
    END IF;
END$$

-- ================================
-- SP 2: Hủy vé
-- ================================
CREATE PROCEDURE sp_CancelTicket(
    IN  p_TicketID INT,
    OUT p_Result   VARCHAR(100)
)
BEGIN
    IF EXISTS (
        SELECT 1 FROM Tickets
        WHERE TicketID = p_TicketID
    ) THEN
        DELETE FROM Tickets WHERE TicketID = p_TicketID;
        SET p_Result = 'SUCCESS: Ticket cancelled successfully!';
    ELSE
        SET p_Result = 'ERROR: Ticket not found!';
    END IF;
END$$

-- ================================
-- SP 3: Kiểm tra ghế trống
-- ================================
CREATE PROCEDURE sp_CheckAvailability(
    IN p_ScreeningID INT
)
BEGIN
    SELECT
        m.MovieTitle,
        r.RoomName,
        s.ScreeningDate,
        s.ScreeningTime,
        r.Capacity                          AS TotalSeats,
        COUNT(t.TicketID)                   AS SoldSeats,
        (r.Capacity - COUNT(t.TicketID))    AS AvailableSeats
    FROM Screenings s
    JOIN Movies m       ON s.MovieID = m.MovieID
    JOIN CinemaRooms r  ON s.RoomID  = r.RoomID
    LEFT JOIN Tickets t ON s.ScreeningID = t.ScreeningID
    WHERE s.ScreeningID = p_ScreeningID
    GROUP BY m.MovieTitle, r.RoomName,
             s.ScreeningDate, s.ScreeningTime, r.Capacity;
END$$

DELIMITER ;