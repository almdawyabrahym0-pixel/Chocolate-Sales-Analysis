/*
Chocolate Sales Analysis — SQL Server / T-SQL
Run after importing the analysis-ready CSV as dbo.chocolate_sales_table.
Metric naming is intentionally conservative: Amount is recorded sales/revenue,
not profit. Profit and ROI require verified cost data that is not present here.
*/

-- 1) Table grain and basic reconciliation
SELECT
    COUNT_BIG(*) AS Row_Count,
    COUNT(DISTINCT Order_ID) AS Distinct_Order_IDs,
    SUM(Amount) AS Recorded_Revenue,
    AVG(Amount) AS Average_Row_Amount,
    SUM(Boxes_Shipped) AS Net_Boxes_Shipped
FROM dbo.chocolate_sales_table;

-- 2) Data-quality exceptions: investigate before business interpretation
SELECT
    SUM(CASE WHEN Order_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Order_ID,
    SUM(CASE WHEN Order_Date IS NULL THEN 1 ELSE 0 END) AS Missing_Order_Date,
    SUM(CASE WHEN Amount IS NULL THEN 1 ELSE 0 END) AS Missing_Amount,
    SUM(CASE WHEN Boxes_Shipped < 0 THEN 1 ELSE 0 END) AS Negative_Box_Rows,
    SUM(CASE WHEN Amount < 0 THEN 1 ELSE 0 END) AS Negative_Amount_Rows,
    SUM(CASE WHEN Price_per_Box <= 0 THEN 1 ELSE 0 END) AS Nonpositive_Price_Rows,
    SUM(CASE WHEN Discount_Pct < 0 OR Discount_Pct > 100 THEN 1 ELSE 0 END) AS Invalid_Discount_Rows
FROM dbo.chocolate_sales_table;

-- 3) Sales by product (not profit ranking)
SELECT
    Product,
    SUM(Amount) AS Recorded_Revenue,
    COUNT_BIG(*) AS Row_Count,
    COUNT(DISTINCT Order_ID) AS Distinct_Orders,
    SUM(Boxes_Shipped) AS Net_Boxes_Shipped
FROM dbo.chocolate_sales_table
GROUP BY Product
ORDER BY Recorded_Revenue DESC;

-- 4) Sales by country
SELECT Country, SUM(Amount) AS Recorded_Revenue,
       COUNT(DISTINCT Order_ID) AS Distinct_Orders
FROM dbo.chocolate_sales_table
GROUP BY Country
ORDER BY Recorded_Revenue DESC;

-- 5) Sales by channel
SELECT Channel, SUM(Amount) AS Recorded_Revenue,
       COUNT(DISTINCT Order_ID) AS Distinct_Orders
FROM dbo.chocolate_sales_table
GROUP BY Channel
ORDER BY Recorded_Revenue DESC;

-- 6) Salesperson performance
SELECT Salesperson, COUNT(DISTINCT Order_ID) AS Distinct_Orders,
       SUM(Amount) AS Recorded_Revenue
FROM dbo.chocolate_sales_table
GROUP BY Salesperson
ORDER BY Recorded_Revenue DESC;

-- 7) Monthly trend
SELECT YEAR(Order_Date) AS Sales_Year,
       MONTH(Order_Date) AS Sales_Month,
       SUM(Amount) AS Recorded_Revenue,
       COUNT(DISTINCT Order_ID) AS Distinct_Orders
FROM dbo.chocolate_sales_table
WHERE Order_Date IS NOT NULL
GROUP BY YEAR(Order_Date), MONTH(Order_Date)
ORDER BY Sales_Year, Sales_Month;

-- 8) Rank salespeople within each country
WITH SalesByPersonCountry AS (
    SELECT Salesperson, Country, SUM(Amount) AS Recorded_Revenue
    FROM dbo.chocolate_sales_table
    GROUP BY Salesperson, Country
)
SELECT Salesperson, Country, Recorded_Revenue,
       RANK() OVER (PARTITION BY Country ORDER BY Recorded_Revenue DESC) AS Sales_Rank
FROM SalesByPersonCountry
ORDER BY Country, Sales_Rank;

-- 9) Power BI reporting view
GO
CREATE OR ALTER VIEW dbo.View_Sales_Dashboard AS
SELECT Order_Date, Product, Country, Channel, Salesperson,
       Amount, Boxes_Shipped, Discount_Pct, Price_per_Box, Marketing_Spend
FROM dbo.chocolate_sales_table;
