-- ================================
-- CINEMA MANAGEMENT SYSTEM
-- File: 01_schema.sql
-- ================================

-- Tạo database
CREATE DATABASE IF NOT EXISTS CinemaDB
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE CinemaDB;

-- ================================
-- BẢNG 1: Movies
-- ================================
CREATE TABLE Movies (
    MovieID         INT AUTO_INCREMENT PRIMARY KEY,
    MovieTitle      VARCHAR(255) NOT NULL,
    Genre           VARCHAR(100) NOT NULL,
    DurationMinutes INT NOT NULL CHECK (DurationMinutes > 0)
);

-- ================================
-- BẢNG 2: CinemaRooms
-- ================================
CREATE TABLE CinemaRooms (
    RoomID      INT AUTO_INCREMENT PRIMARY KEY,
    RoomName    VARCHAR(100) NOT NULL UNIQUE,
    Capacity    INT NOT NULL CHECK (Capacity > 0)
);

-- ================================
-- BẢNG 3: Screenings
-- ================================
CREATE TABLE Screenings (
    ScreeningID     INT AUTO_INCREMENT PRIMARY KEY,
    MovieID         INT NOT NULL,
    RoomID          INT NOT NULL,
    ScreeningDate   DATE NOT NULL,
    ScreeningTime   TIME NOT NULL,
    FOREIGN KEY (MovieID) REFERENCES Movies(MovieID)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (RoomID)  REFERENCES CinemaRooms(RoomID)
        ON DELETE CASCADE ON UPDATE CASCADE,
    UNIQUE (RoomID, ScreeningDate, ScreeningTime)
);

-- ================================
-- BẢNG 4: Customers
-- ================================
CREATE TABLE Customers (
    CustomerID      INT AUTO_INCREMENT PRIMARY KEY,
    CustomerName    VARCHAR(255) NOT NULL,
    PhoneNumber     VARCHAR(15)  NOT NULL UNIQUE
);

-- ================================
-- BẢNG 5: Tickets
-- ================================
CREATE TABLE Tickets (
    TicketID    INT AUTO_INCREMENT PRIMARY KEY,
    CustomerID  INT NOT NULL,
    ScreeningID INT NOT NULL,
    SeatNumber  VARCHAR(10) NOT NULL,
    FOREIGN KEY (CustomerID)  REFERENCES Customers(CustomerID)
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (ScreeningID) REFERENCES Screenings(ScreeningID)
        ON DELETE CASCADE ON UPDATE CASCADE,
    UNIQUE (ScreeningID, SeatNumber)
);