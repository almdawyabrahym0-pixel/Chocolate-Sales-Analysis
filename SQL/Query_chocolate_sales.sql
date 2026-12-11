SELECT TOP 20 * FROM chocolate_sales_table;

-- 2. إجمالي المبيعات وعدد الطلبات
SELECT 
    SUM(Amount) AS Total_Revenue,
    COUNT(Order_ID) AS Total_Orders,
    AVG(Amount) AS Average_Order_Value
FROM chocolate_sales_table;

-- 3. أفضل 10 منتجات مبيعاً (من حيث الربح)
SELECT TOP 10
    Product, 
    SUM(Amount) AS Total_Sales,
    SUM(Boxes_Shipped) AS Total_Boxes
FROM chocolate_sales_table
GROUP BY Product
ORDER BY Total_Sales DESC;

-- 4. المبيعات حسب الدولة
SELECT 
    Country, 
    SUM(Amount) AS Total_Revenue
FROM chocolate_sales_table
GROUP BY Country
ORDER BY Total_Revenue DESC;

-- 5. أداء البائعين
SELECT 
    Salesperson, 
    COUNT(Order_ID) AS Total_Orders,
    SUM(Amount) AS Total_Revenue
FROM chocolate_sales_table
GROUP BY Salesperson
ORDER BY Total_Revenue DESC;

-- 6. تحليل المبيعات حسب الشهور (Time Series Analysis)
SELECT 
    YEAR(Order_Date) AS Sales_Year,
    MONTH(Order_Date) AS Sales_Month,
    SUM(Amount) AS Monthly_Revenue
FROM chocolate_sales_table
GROUP BY YEAR(Order_Date), MONTH(Order_Date)
ORDER BY Sales_Year, Sales_Month;

-- 7. تحليل متقدم (ترتيب البائعين داخل كل دولة باستخدام Window Functions)
SELECT 
    Salesperson, 
    Country, 
    SUM(Amount) AS Total_Sales,
    RANK() OVER (PARTITION BY Country ORDER BY SUM(Amount) DESC) AS Sales_Rank
FROM chocolate_sales_table
GROUP BY Salesperson, Country;

-- 8. إنشاء View جاهز لـ Power BI
GO
CREATE VIEW View_Sales_Dashboard AS
SELECT 
    Order_Date,
    Product,
    Country,
    Channel,
    Salesperson,
    Amount,
    Boxes_Shipped,
    Discount_Pct
FROM chocolate_sales_table;
GO