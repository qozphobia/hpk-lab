SELECT p.ProductId, p.Name, c.Name AS Category, p.Price
FROM dbo.Products p
JOIN dbo.Categories c ON p.CategoryId = c.CategoryId
ORDER BY p.Price DESC;

INSERT INTO dbo.Products (ProductId, StudentId, Name, CategoryId, Price, InStock)
VALUES (N'p-004', N'student-001', N'Web Camera', 1, 54.00, 1);
UPDATE dbo.Products SET Price = 49.00 WHERE ProductId = N'p-004';
DELETE FROM dbo.Products WHERE ProductId = N'p-004';

INSERT INTO dbo.Products (ProductId, StudentId, Name, CategoryId, Price, InStock)
VALUES (N'p-invalid', N'student-001', N'Invalid Product', 999, 10.00, 1);
