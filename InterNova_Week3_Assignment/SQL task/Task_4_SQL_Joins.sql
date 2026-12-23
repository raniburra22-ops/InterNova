USE flipkart;

-- INNER Join
SELECT
    t1.user_id,
    t1.name,
    t1.city,
    t2.order_id,
    t2.order_date
FROM users t1
INNER JOIN orders t2
ON t1.user_id = t2.user_id;

-- LEFT Join
SELECT
    t1.user_id,
    t1.name,
    t2.order_id,
    t2.order_date
FROM users t1
LEFT JOIN orders t2
ON t2.user_id = t2.user_id;

-- RIGHT Join
SELECT
    t2.order_id,
    t2.order_date,
    t1.user_id,
    t1.name
FROM users t1
RIGHT JOIN orders t2
ON t1.user_id = t2.user_id;

-- INNER JOIN retrieves records that have matching values in both tables.
-- LEFT JOIN retrieves all records from the left table and matching records from the right table.
-- RIGHT JOIN retrieves all records from the right table and matching records from the left table.
