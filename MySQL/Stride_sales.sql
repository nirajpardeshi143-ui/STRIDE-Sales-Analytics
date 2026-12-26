USE stride_db;

-- #1 Overall Business Performance
SELECT COUNT(DISTINCT Order_ID) AS total_orders,
       ROUND(SUM(Sales), 2)     AS total_sales,
       ROUND(SUM(Cost), 2)      AS total_cost,
       ROUND(SUM(Profit), 2)    AS total_profit,
       ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS profit_margin
FROM sales_data;

-- #2 Product & Category Performance (Top 5)
SELECT Category,
       Product_Name,
       ROUND(SUM(Sales), 2)  AS total_sales,
       ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY Category, Product_Name
ORDER BY total_sales DESC, total_profit DESC
LIMIT 5;

-- #3 Monthly Sales & Profit Analysis
SELECT Order_Month,
       ROUND(SUM(Sales), 2)  AS total_sales,
       ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY Order_Month
ORDER BY Order_Month;

-- #4 Regional & City Performance
-- Part A: Region Analysis
-- Q1. Region-wise Total Sales
SELECT Region, ROUND(SUM(Sales), 2) AS total_sales
FROM sales_data
GROUP BY Region;

-- Q2. Region-wise Total Profit
SELECT Region, ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY Region;

-- Q3. Region-wise Total Orders
SELECT Region, COUNT(DISTINCT Order_ID) AS total_orders
FROM sales_data
GROUP BY Region;

-- Part B: City Analysis
-- Q4. City-wise Total Sales
SELECT City, ROUND(SUM(Sales), 2) AS total_sales
FROM sales_data
GROUP BY City;

-- Q5. City-wise Total Profit
SELECT City, ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY City;

-- Part C: Ranking Analysis
-- Q6. Top 5 Cities by Sales
SELECT City, ROUND(SUM(Sales), 2) AS total_sales
FROM sales_data
GROUP BY City
ORDER BY total_sales DESC
LIMIT 5;

-- Q7. Top 5 Cities by Profit
SELECT City, ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY City
ORDER BY total_profit DESC
LIMIT 5;

-- Q8. Lowest-performing Region by Sales
SELECT Region, ROUND(SUM(Sales), 2) AS total_sales
FROM sales_data
GROUP BY Region
ORDER BY total_sales ASC
LIMIT 1;

-- #5 Customer Segment & Sales Channel Analysis
-- Segment-wise (Q1 to Q4: upar wali row = best segment by Sales)
SELECT Customer_Segment,
       COUNT(DISTINCT Order_ID) AS total_orders,
       ROUND(SUM(Sales), 2)     AS total_sales,
       ROUND(SUM(Profit), 2)    AS total_profit
FROM sales_data
GROUP BY Customer_Segment
ORDER BY total_sales DESC;

-- Channel-wise (Q5 to Q8: upar wali row = best channel by Profit)
SELECT Sales_Channel,
       COUNT(DISTINCT Order_ID) AS total_orders,
       ROUND(SUM(Sales), 2)     AS total_sales,
       ROUND(SUM(Profit), 2)    AS total_profit
FROM sales_data
GROUP BY Sales_Channel
ORDER BY total_profit DESC;

-- #6 Discount Analysis
-- 1. Discount-wise Total Orders
SELECT Discount, COUNT(DISTINCT Order_ID) AS total_orders
FROM sales_data
GROUP BY Discount
ORDER BY Discount;

-- 2. Discount-wise Total Sales
SELECT Discount, ROUND(SUM(Sales), 2) AS total_sales
FROM sales_data
GROUP BY Discount
ORDER BY Discount;

-- 3. Discount-wise Total Profit
SELECT Discount, ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY Discount
ORDER BY Discount;

-- 4. Discount-wise Average Profit
SELECT Discount, ROUND(AVG(Profit), 2) AS average_profit
FROM sales_data
GROUP BY Discount
ORDER BY Discount;

-- 5. Discount-wise Profit Margin
SELECT Discount,
       ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS profit_margin
FROM sales_data
GROUP BY Discount
ORDER BY Discount;

-- 6. Discount level with highest total profit
SELECT Discount, ROUND(SUM(Profit), 2) AS total_profit
FROM sales_data
GROUP BY Discount
ORDER BY total_profit DESC
LIMIT 1;

-- 7. 0% vs 20% discount profitability
SELECT Discount,
       COUNT(DISTINCT Order_ID) AS total_orders,
       ROUND(SUM(Sales), 2)     AS total_sales,
       ROUND(SUM(Profit), 2)    AS total_profit,
       ROUND(AVG(Profit), 2)    AS average_profit,
       ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS profit_margin
FROM sales_data
WHERE Discount IN (0, 0.2)
GROUP BY Discount;

-- #7 Order Status Analysis
-- Q1, Q2, Q3: Delivered, Returned, Cancelled Orders
SELECT COUNT(DISTINCT CASE WHEN Order_Status = 'Delivered' THEN Order_ID END) AS delivered_orders,
       COUNT(DISTINCT CASE WHEN Order_Status = 'Returned'  THEN Order_ID END) AS returned_orders,
       COUNT(DISTINCT CASE WHEN Order_Status = 'Cancelled' THEN Order_ID END) AS cancelled_orders
FROM sales_data;

-- Q4, Q5, Q6: Percentages
SELECT ROUND(COUNT(DISTINCT CASE WHEN Order_Status = 'Delivered' THEN Order_ID END) * 100 / COUNT(DISTINCT Order_ID), 2) AS delivered_pct,
       ROUND(COUNT(DISTINCT CASE WHEN Order_Status = 'Returned'  THEN Order_ID END) * 100 / COUNT(DISTINCT Order_ID), 2) AS returned_pct,
       ROUND(COUNT(DISTINCT CASE WHEN Order_Status = 'Cancelled' THEN Order_ID END) * 100 / COUNT(DISTINCT Order_ID), 2) AS cancelled_pct
FROM sales_data;

-- Q7: Product-wise Returned Orders
SELECT Product_Name, COUNT(DISTINCT Order_ID) AS returned_orders
FROM sales_data
WHERE Order_Status = 'Returned'
GROUP BY Product_Name
ORDER BY returned_orders DESC;

-- Q8: Region-wise Cancelled Orders
SELECT Region, COUNT(DISTINCT Order_ID) AS cancelled_orders
FROM sales_data
WHERE Order_Status = 'Cancelled'
GROUP BY Region
ORDER BY cancelled_orders DESC;

-- Q9: Sales Channel-wise Order Status distribution
SELECT Sales_Channel,
       COUNT(DISTINCT CASE WHEN Order_Status = 'Delivered' THEN Order_ID END) AS delivered,
       COUNT(DISTINCT CASE WHEN Order_Status = 'Returned'  THEN Order_ID END) AS returned,
       COUNT(DISTINCT CASE WHEN Order_Status = 'Cancelled' THEN Order_ID END) AS cancelled
FROM sales_data
GROUP BY Sales_Channel;

