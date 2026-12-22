USE flipkart;
-- WHERE clause
SELECT * FROM order_details
WHERE amount > 1000;
SELECT * FROM order_details
WHERE quantity >= 5;

-- comparison operators
SELECT * FROM order_details
WHERE quantity != 5;

SELECT * FROM order_details
WHERE amount < 500;

-- ORDER BY
SELECT *
FROM order_details
ORDER BY amount ASC;

SELECT *
FROM order_details
ORDER BY amount DESC;

-- Aggregate Functions
SELECT
    COUNT(*) AS Total_Records,
    SUM(amount) AS Total_Amount,
    AVG(amount) AS Average_Amount,
    MIN(amount) AS Minimum_Amount,
    MAX(amount) AS Maximum_Amount
FROM order_details;