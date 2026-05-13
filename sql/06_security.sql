-- ================================
-- File: 06_security.sql
-- ================================

USE CinemaDB;

-- ================================
-- XÓA USER CŨ NẾU CÓ
-- ================================
DROP USER IF EXISTS 'cinema_admin'@'localhost';
DROP USER IF EXISTS 'ticket_clerk'@'localhost';

-- ================================
-- TẠO USER ADMIN
-- Có toàn quyền trên CinemaDB
-- ================================
CREATE USER 'cinema_admin'@'localhost'
    IDENTIFIED BY 'Admin@123';

GRANT ALL PRIVILEGES ON CinemaDB.*
    TO 'cinema_admin'@'localhost';

-- ================================
-- TẠO USER TICKET CLERK
-- Chỉ có quyền hạn chế
-- ================================
CREATE USER 'ticket_clerk'@'localhost'
    IDENTIFIED BY 'Clerk@123';

-- Chỉ được xem phim, phòng, lịch chiếu
GRANT SELECT ON CinemaDB.Movies
    TO 'ticket_clerk'@'localhost';

GRANT SELECT ON CinemaDB.CinemaRooms
    TO 'ticket_clerk'@'localhost';

GRANT SELECT ON CinemaDB.Screenings
    TO 'ticket_clerk'@'localhost';

-- Được xem và thêm khách hàng
GRANT SELECT, INSERT ON CinemaDB.Customers
    TO 'ticket_clerk'@'localhost';

-- Được xem, thêm, xóa vé
GRANT SELECT, INSERT, DELETE ON CinemaDB.Tickets
    TO 'ticket_clerk'@'localhost';

-- Áp dụng quyền
FLUSH PRIVILEGES;

-- ================================
-- KIỂM TRA QUYỀN
-- ================================
SHOW GRANTS FOR 'cinema_admin'@'localhost';
SHOW GRANTS FOR 'ticket_clerk'@'localhost';