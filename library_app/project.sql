CREATE DATABASE IF NOT EXISTS project;
USE project;

CREATE SCHEMA IF NOT EXISTS project;
USE project;

CREATE TABLE Publisher (  
PublisherID INT PRIMARY KEY AUTO_INCREMENT,  
Name VARCHAR(100),  
Address VARCHAR(255),  
ContactEmail VARCHAR(100)  
); 

-- Book Table  

CREATE TABLE Book (  
BookID INT PRIMARY KEY AUTO_INCREMENT,  
Title VARCHAR(255),  
ISBN VARCHAR(20) UNIQUE,  
PublicationYear YEAR,  
Edition VARCHAR(50),  
Category VARCHAR(50),  
ShelfLocation VARCHAR(50),  
State ENUM('Available', 'Checked Out', 'Lost'),  
PublisherID INT, FOREIGN KEY (PublisherID) REFERENCES Publisher(PublisherID)  
); 

ALTER TABLE Book
RENAME COLUMN Status to State;


-- Author Table  

CREATE TABLE Author (  
AuthorID INT PRIMARY KEY AUTO_INCREMENT,  
Name VARCHAR(100),  
Nationality VARCHAR(50),  
BirthYear YEAR,  
Biography TEXT  
); 

-- BookAuthor Junction Table  

CREATE TABLE BookAuthor (  
BookID INT,  
AuthorID INT,  
PRIMARY KEY (BookID, AuthorID),  
FOREIGN KEY (BookID) REFERENCES Book(BookID),  
FOREIGN KEY (AuthorID) REFERENCES Author(AuthorID)  
); 

-- Member Table  

CREATE TABLE Member (  
MemberID INT PRIMARY KEY AUTO_INCREMENT,  
Name VARCHAR(100),  
Email VARCHAR(100),  
Phone VARCHAR(20), 
Address VARCHAR(255),  
MembershipDate DATE,  
MembershipType ENUM('Student', 'Adult', 'Premium'),  
BorrowLimit INT  
); 

-- Loan Table 

CREATE TABLE Loan (  
LoanID INT PRIMARY KEY AUTO_INCREMENT,  
BookID INT,  
MemberID INT,  
CheckoutDate DATE,  
DueDate DATE,  
ReturnDate DATE,  
FineAmount DECIMAL(6,2),  
FOREIGN KEY (BookID) REFERENCES Book(BookID),  
FOREIGN KEY (MemberID) REFERENCES Member(MemberID)  
); 

-- BookCopy Table  

CREATE TABLE BookCopy (  
CopyID INT PRIMARY KEY AUTO_INCREMENT,  
BookID INT,  
State ENUM('Available', 'Lost', 'Damaged'),  
AcquisitionDate DATE,  
FOREIGN KEY (BookID) REFERENCES Book(BookID)  
); 

ALTER TABLE BookCopy
RENAME COLUMN Status to State;


-- Genre Table  

CREATE TABLE Genre (  
GenreID INT PRIMARY KEY AUTO_INCREMENT,  
GenreName  
VARCHAR(50)  
); 

-- BookGenre Junction Table  

CREATE TABLE BookGenre (  
BookID INT,  
GenreID INT,  
PRIMARY KEY (BookID, GenreID),  
FOREIGN KEY (BookID) REFERENCES Book(BookID),  
FOREIGN KEY (GenreID) REFERENCES Genre(GenreID)  
);  

-- Reservation Table  

CREATE TABLE Reservation (  
ReservationID INT PRIMARY KEY AUTO_INCREMENT,  
BookID INT,  
MemberID INT,  
ReservationDate DATE,  
ExpiryDate DATE,  
FOREIGN KEY (BookID) REFERENCES Book(BookID),  
FOREIGN KEY (MemberID) REFERENCES Member(MemberID)  
); 

-- Fine Table  

CREATE TABLE Fine (  
FineID INT PRIMARY KEY AUTO_INCREMENT,  
LoanID INT,  
Amount DECIMAL(6,2),  
IssueDate DATE,  
PaymentStatus ENUM('Paid', 'Unpaid'),  
FOREIGN KEY (LoanID) REFERENCES Loan(LoanID)  
); 

-- Sample Publishers 
INSERT INTO Publisher (Name, Address, ContactEmail) VALUES 
('Pearson', '123 Book St, NY', 'contact@pearson.com'), 
('McGraw Hill', '456 Learning Ave, CA', 'info@mcgrawhill.com'); 
 
-- Sample Books 
INSERT INTO Book (Title, ISBN, PublicationYear, Edition, Category, ShelfLocation, Status, PublisherID) VALUES 
('Introduction to Java', '9780135166307', 2021, '3rd', 'Technology', 'A1', 'Available', 1), 
('Database Systems', '9781260799347', 2022, '2nd', 'Education', 'B2', 'Available', 2); 
 
-- Sample Authors 
INSERT INTO Author (Name, Nationality, BirthYear, Biography) VALUES 
('John Doe', 'USA', 1980, 'Java expert'), 
('Jane Smith', 'Canada', 1975, 'Database specialist'); 
 
-- BookAuthor relations 
INSERT INTO BookAuthor (BookID, AuthorID) VALUES 
(1, 1), 
(2, 2); 
 
-- Sample Genres 
INSERT INTO Genre (GenreName) VALUES 
('Technology'), 
('Education'); 
 
-- BookGenre relations 
INSERT INTO BookGenre (BookID, GenreID) VALUES 
(1, 1), 
(2, 2); 
 
-- Sample Members 
INSERT INTO Member (Name, Email, Phone, Address, MembershipDate, MembershipType, BorrowLimit) VALUES 
('Alice Johnson', 'alice@example.com', '1234567890', '789 Library Rd', '2024-01-01', 'Student', 3), 
('Bob Williams', 'bob@example.com', '0987654321', '456 Reader Ln', '2023-06-15', 'Adult', 5); 
 
-- Sample Loans 
INSERT INTO Loan (BookID, MemberID, CheckoutDate, DueDate, ReturnDate, FineAmount) VALUES 
(1, 1, '2024-03-01', '2024-03-15', NULL, 0.00), 
(2, 2, '2024-03-05', '2024-03-20', '2024-03-18', 0.00); 
 
-- Sample Book Copies 
INSERT INTO BookCopy (BookID, Status, AcquisitionDate) VALUES 
(1, 'Available', '2023-01-01'), 
(2, 'Available', '2023-06-15'); 
 
-- Sample Reservations 
INSERT INTO Reservation (BookID, MemberID, ReservationDate, ExpiryDate) VALUES 
(1, 2, '2024-04-10', '2024-04-13'); 
 
-- Sample Fines 
INSERT INTO Fine (LoanID, Amount, IssueDate, PaymentStatus) VALUES 
(1, 5.00, '2024-03-20', 'Unpaid');