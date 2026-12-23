USE flipkart;

-- 1.Find orders details having amount greater than average amount.
SELECT *
FROM order_details
WHERE amount > (
    SELECT AVG(amount)
    FROM order_details
);

-- 2.Find order details having profit greater than average profit.
SELECT *
FROM order_details
WHERE profit > (
    SELECT AVG(profit)
    FROM order_details
);