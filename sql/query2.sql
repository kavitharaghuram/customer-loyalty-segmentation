-- Question 2:
-- Which seasons and categories are associated with lower-tenure
-- customers versus those with high previous purchase counts?

SELECT
    Category,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty,
    COUNT(*) AS Customer_Count
FROM customers
GROUP BY Category
ORDER BY Avg_Previous_Purchases DESC;

SELECT
    Season,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty,
    COUNT(*) AS Customer_Count
FROM customers
GROUP BY Season
ORDER BY Avg_Previous_Purchases DESC;