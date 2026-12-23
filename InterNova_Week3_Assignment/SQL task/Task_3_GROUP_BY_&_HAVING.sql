USE flipkart;

SELECT
    t2.category,
    COUNT(t1.order_id) AS Total_Orders,
    SUM(t1.amount) AS Total_Sales,
    AVG(t1.amount) AS Average_Sales,
    SUM(t1.profit) AS Total_Profit
FROM order_details t1
JOIN category t2
    ON t1.category_id = t2.category_id
GROUP BY t2.category
HAVING SUM(t1.amount) > 50000