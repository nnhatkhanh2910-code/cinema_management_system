-- ================================
-- File: 05_functions_triggers.sql
-- ================================

USE CinemaDB;

DELIMITER $$

-- ================================
-- FUNCTION 1: Calculate Occupancy Rate
-- ================================
CREATE FUNCTION fn_OccupancyRate(p_ScreeningID INT)
RETURNS DECIMAL(5,2)
DETERMINISTIC
BEGIN
    DECLARE v_Capacity INT DEFAULT 0;
    DECLARE v_Sold     INT DEFAULT 0;

    SELECT r.Capacity INTO v_Capacity
    FROM Screenings s
    JOIN CinemaRooms r ON s.RoomID = r.RoomID
    WHERE s.ScreeningID = p_ScreeningID;

    SELECT COUNT(*) INTO v_Sold
    FROM Tickets
    WHERE ScreeningID = p_ScreeningID;

    IF v_Capacity = 0 THEN
        RETURN 0;
    END IF;

    RETURN ROUND((v_Sold / v_Capacity) * 100, 2);
END$$


-- ================================
-- FUNCTION 2: Count Total Tickets
-- ================================
CREATE FUNCTION fn_TotalTickets(p_ScreeningID INT)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE v_Total INT DEFAULT 0;

    SELECT COUNT(*) INTO v_Total
    FROM Tickets
    WHERE ScreeningID = p_ScreeningID;

    RETURN v_Total;
END$$


-- ================================
-- TRIGGER: Prevent Overbooking
-- AND Duplicate Seat Booking
-- ================================
CREATE TRIGGER trg_PreventOverbooking
BEFORE INSERT ON Tickets
FOR EACH ROW
BEGIN
    DECLARE v_Capacity INT DEFAULT 0;
    DECLARE v_Sold     INT DEFAULT 0;
    DECLARE v_SeatExist INT DEFAULT 0;

    -- Get room capacity
    SELECT r.Capacity INTO v_Capacity
    FROM Screenings s
    JOIN CinemaRooms r ON s.RoomID = r.RoomID
    WHERE s.ScreeningID = NEW.ScreeningID;

    -- Count sold tickets
    SELECT COUNT(*) INTO v_Sold
    FROM Tickets
    WHERE ScreeningID = NEW.ScreeningID;

    -- Check duplicate seat
    SELECT COUNT(*) INTO v_SeatExist
    FROM Tickets
    WHERE ScreeningID = NEW.ScreeningID
      AND SeatNumber = NEW.SeatNumber;

    -- Prevent duplicate seat booking
    IF v_SeatExist > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT =
        'ERROR: This seat has already been booked for this screening!';
    END IF;

    -- Prevent room overbooking
    IF v_Sold >= v_Capacity THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT =
        'ERROR: Room is fully booked! Cannot book more tickets.';
    END IF;

END$$

DELIMITER ;