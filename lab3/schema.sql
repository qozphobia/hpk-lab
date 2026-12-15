CREATE TABLE dbo.Categories (
    CategoryId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE dbo.Products (
    ProductId NVARCHAR(50) PRIMARY KEY,
    StudentId NVARCHAR(50) NOT NULL,
    Name NVARCHAR(200) NOT NULL,
    CategoryId INT NOT NULL,
    Price DECIMAL(10,2) NOT NULL CHECK (Price >= 0),
    InStock BIT NOT NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
    CONSTRAINT FK_Products_Categories
        FOREIGN KEY (CategoryId) REFERENCES dbo.Categories(CategoryId)
);

INSERT INTO dbo.Categories (Name) VALUES (N'hardware'), (N'software');

INSERT INTO dbo.Products (ProductId, StudentId, Name, CategoryId, Price, InStock)
VALUES
    (N'p-001', N'student-001', N'Mechanical Keyboard', 1, 79.90, 1),
    (N'p-002', N'student-001', N'USB-C Hub', 1, 42.50, 1),
    (N'p-003', N'student-001', N'Cloud Notes Subscription', 2, 12.00, 0);
