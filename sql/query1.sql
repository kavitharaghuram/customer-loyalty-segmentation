-- Question 1:
-- What separates high-value customers from low-value customers,
-- and which profiles show the strongest repeat purchase behavior?

SELECT
    Category,
    ROUND(AVG(Value_Score),2) AS Avg_Value,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty
FROM customers
GROUP BY Category
ORDER BY Avg_Value DESC;

SELECT
    Subscription_Status,
    ROUND(AVG(Value_Score),2) AS Avg_Value,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases
FROM customers
GROUP BY Subscription_Status;

SELECT
    Frequency_of_Purchases,
    ROUND(AVG(Value_Score),2) AS Avg_Value,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases
FROM customers
GROUP BY Frequency_of_Purchases
ORDER BY Avg_Value DESC;

SELECT
    Promotional_Reliance,
    ROUND(AVG(Value_Score),2) AS Avg_Value,
    ROUND(AVG(Loyalty_Score),2) AS Avg_Loyalty,
    ROUND(AVG(Previous_Purchases),2) AS Avg_Previous_Purchases
FROM customers
GROUP BY Promotional_Reliance;

