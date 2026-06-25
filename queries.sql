CREATE TABLE Products (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) UNIQUE NOT NULL,
    Type NVARCHAR(50),
    Color NVARCHAR(50),
    Calories INT,
    Description NVARCHAR(255)
);