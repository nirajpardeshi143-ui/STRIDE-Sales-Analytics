# STRIDE -- Retail Sales Analytics

A retail sales analytics project focused on understanding business
performance through **Python, MySQL, and Power BI**. The project
analyzes 1,000 retail transactions to identify sales and profit trends,
top-performing products and categories, regional performance,
sales-channel contribution, customer-segment performance, and
discount-related profitability patterns.

**GitHub Repository:**
https://github.com/nirajpardeshi143-ui/STRIDE-Sales-Analytics

------------------------------------------------------------------------

## 1. Project Objectives

-   Measure overall sales, profit, order volume, average order value,
    and profit margin.
-   Identify the best-performing product categories and products.
-   Analyze monthly sales and profit trends.
-   Compare sales and profitability across regions and cities.
-   Evaluate sales-channel performance.
-   Understand customer-segment contribution.
-   Examine how discount levels relate to profitability.
-   Translate the findings into practical business recommendations.

## 2. Dataset Overview

The project uses a retail transaction dataset containing **1,000 rows
and 19 original columns**.

  -----------------------------------------------------------------------
  Area                                Fields
  ----------------------------------- -----------------------------------
  Order details                       `Order_ID`, `Order_Date`,
                                      `Order_Status`

  Customer details                    `Customer_ID`, `Customer_Segment`,
                                      `City`, `Region`

  Sales details                       `Sales_Channel`, `Quantity`,
                                      `Unit_Price`, `Discount`, `Sales`

  Product details                     `Product_ID`, `Product_Name`,
                                      `Category`

  Financial details                   `Cost`, `Profit`, `Shipping_Cost`

  Payment details                     `Payment_Method`
  -----------------------------------------------------------------------

### Dataset files

-   Original dataset: `data/STRIDE_Sales_Data_1000_Rows.csv`
-   Cleaned dataset: `data/STRIDE_Cleaned_Data.csv`

## 3. Tools & Technologies

  -----------------------------------------------------------------------
  Tool                                Purpose
  ----------------------------------- -----------------------------------
  Python                              Data inspection, cleaning,
                                      validation, feature engineering,
                                      and EDA

  Pandas                              Data manipulation and cleaning

  NumPy                               Numerical operations

  Matplotlib                          Exploratory data visualizations

  MySQL                               SQL-based business analysis

  Power BI                            Interactive business dashboard

  Excel                               Optional cross-checking

  Git & GitHub                        Version control and project
                                      portfolio
  -----------------------------------------------------------------------

## 4. Project Workflow

``` text
Retail Sales CSV
      |
      v
Python: Inspection and Cleaning
      |
      v
Data Validation
      |
      v
Feature Engineering
      |
      v
Exploratory Data Analysis (EDA)
      |
      v
Matplotlib Visualizations
      |
      v
Cleaned CSV
      |
      v
MySQL: Business Questions
      |
      v
Power BI: Interactive Dashboard
      |
      v
Business Insights Report
      |
      v
GitHub Portfolio
```

## 5. Python -- Data Cleaning, Validation & EDA

Python was used for data inspection, cleaning, validation, feature
engineering, exploratory analysis, and chart creation.

### Key cleaning and validation work

-   Converted `Order_Date` to a datetime data type.
-   Converted `Discount` from percentage text values to numeric decimal
    values.
-   Standardized inconsistent payment-method text (for example, `upi` to
    `UPI`).
-   Checked missing values and duplicate records.
-   Checked uniqueness of `Order_ID`.
-   Validated the profit calculation using `Sales - Cost`.

### Validation results

  Validation                                                   Result
  --------------------------------------------- ---------------------
  Dataset rows                                                  1,000
  Missing values in final cleaned dataset                           0
  Duplicate rows                                                    0
  Duplicate `Order_ID` values                                       0
  Profit calculation matches (`Sales - Cost`)     1,000 of 1,000 rows

The cleaned dataset contains **1,000 rows and 22 columns**, including
the additional engineered fields.

### Python files

-   `python/inspection and cleaning.py`
-   `python/visualization.py`

## 6. Exploratory Data Analysis -- Matplotlib Charts

The following charts were created during EDA.

### 6.1 Monthly Profit Trend

Shows how profit changes month by month and helps identify stronger and
weaker periods.

![Monthly Profit Trend](Screenshot/Monthly%20Profit%20Trend.png)

### 6.2 Monthly Sales Trend

Shows monthly sales performance and highlights seasonal or time-based
variation in the dataset.

![Monthly Sales Trend](Screenshot/Monthly%20Sales%20Trend.png)

### 6.3 Orders by Status

Compares the number of delivered, returned, and cancelled orders.

![Orders by Status](Screenshot/Order%20By%20Status.png)

### 6.4 Profit by Discount Level

Compares total profit across discount levels to understand how
profitability varies with discounting.

![Profit by Discount
Level](Screenshot/Profit%20By%20Discount%20Level.png)

### 6.5 Sales by Category

Compares sales contribution across product categories.

![Sales by Category](Screenshot/Sales%20by%20category.png)

### 6.6 Sales by City

Highlights the cities contributing the most sales.

![Sales by City](Screenshot/Sales%20by%20city.png)

### 6.7 Sales by Customer Segment

Compares sales contribution from Corporate, Sports Club, and Individual
customers.

![Sales by Customer
Segment](Screenshot/Sales%20By%20Customer%20Segment.png)

### 6.8 Sales by Product

Identifies products with the highest sales contribution.

![Sales by Product](Screenshot/Sales%20By%20Product.png)

### 6.9 Sales by Region

Compares sales performance across business regions.

![Sales by Region](Screenshot/Sales%20By%20Region.png)

### 6.10 Sales by Sales Channel

Compares sales contribution across Online, Retail Store, and Marketplace
channels.

![Sales by Sales Channel](Screenshot/Sales%20By%20Sales%20Channel.png)

## 7. MySQL -- Business Analysis

MySQL was used to answer the project's business questions using the
cleaned dataset.

The SQL analysis covers:

1.  Overall business performance -- sales, profit, orders, AOV, and
    profit margin.
2.  Category performance -- sales and profit by category.
3.  Sales and profit trends -- monthly performance.
4.  Regional performance -- sales and profit by region and city.
5.  Sales-channel performance -- orders, sales, profit, and AOV by
    channel.
6.  Product performance -- top products by sales and profit.
7.  Customer-segment analysis -- sales, profit, and order contribution
    by segment.
8.  Business insights and recommendations -- interpretation of the
    analysis findings.

**SQL file:** `MySQL/Stride_sales.sql`

## 8. Power BI -- Interactive Dashboard

The Power BI dashboard brings the key business metrics and analysis
together in an interactive view.

### Dashboard KPIs

-   Total Sales
-   Total Profit
-   Total Orders
-   Profit Margin

### Dashboard visuals

-   Monthly Sales Trend
-   Sales by Category
-   Sales by Product
-   Sales by Region
-   Sales by Customer Segment
-   Sales by Sales Channel
-   Orders by Status
-   Profit by Discount Level

### Interactive filters

-   Date
-   Region
-   Category
-   Customer Segment

**Power BI file:** `powerBI/Stride_Dashboard.pbix`

Open the PBIX file in Power BI Desktop to interact with the dashboard.
Dashboard image previews can be added to this section when the exported
screenshots are placed in the repository.

## 9. Key Business Findings

The following findings are based on the analyzed dataset and supplied
SQL/Python outputs.

### Overall performance

  Metric                      Result
  --------------------- ------------
  Total Sales             164,860.24
  Total Cost              105,140.96
  Total Profit             59,719.28
  Total Orders                 1,000
  Average Order Value         164.86
  Profit Margin               36.22%
  Total Quantity               2,409

*The dataset does not specify a currency, so no currency symbol is
assigned.*

### Category performance

-   Footwear is the leading category in sales and profit.
-   Apparel is the second-largest category.
-   Accessories contributes the smallest share among the three
    categories.

### Time trends

-   December records the highest monthly sales and profit.
-   October records the lowest monthly sales and profit.

### Regional performance

-   West and South are the leading regions by sales.
-   Bengaluru records the highest city-level sales.
-   Pune records the highest city-level profit among the cities
    analyzed.

### Sales-channel performance

-   Online leads in order count, sales, and profit.
-   Retail Store has the highest average order value among the three
    channels.

### Product performance

-   Football Boots is the top product by sales and profit.
-   Four of the top five products by sales belong to Footwear.

### Customer-segment performance

-   Corporate is the leading customer segment by orders, sales, and
    profit.
-   Sports Club is close behind Corporate.

### Discount and order status

-   The 0% discount group has the highest total profit and profit
    margin.
-   Profit per order and profit margin decrease across the higher
    discount groups in this dataset.
-   896 orders are Delivered, 65 are Returned, and 39 are Cancelled.

## 10. Business Recommendations

1.  **Prioritize strong product categories:** Review inventory and
    promotional planning for Footwear, while investigating opportunities
    to improve Accessories performance.
2.  **Review discount effectiveness:** Evaluate discounts using order
    volume, average profit per order, and profit margin rather than
    sales alone.
3.  **Study regional opportunities:** Learn from the performance of West
    and South and investigate growth opportunities in lower-performing
    regions.
4.  **Strengthen online performance:** Review what is driving the Online
    channel's lead and assess whether successful practices can be
    applied to other channels.
5.  **Retain valuable customer segments:** Understand the needs of
    Corporate and Sports Club customers and evaluate opportunities to
    improve retention.
6.  **Review returns and cancellations:** Investigate the reasons behind
    returned and cancelled orders, including products and regions with
    higher counts.

## 11. Important Analysis Notes & Limitations

-   The analysis is based on the available 1,000 transaction records.
-   Currency is not specified in the dataset.
-   `Shipping_Cost` is maintained as a separate field and is not
    deducted in the reported profit calculation.
-   Returned and cancelled records contain financial values. Their
    accounting treatment should be confirmed before treating the
    reported sales and profit as realized business results.
-   The relationship between discount levels and profit is
    observational; it does not establish that discounts caused the
    change in profitability.
-   The findings describe this dataset and should not automatically be
    generalized to an entire retail business.

## 12. Project Deliverables

  Deliverable                      Location
  -------------------------------- ---------------
  Business Requirements Document   `BRD/`
  Original and cleaned datasets    `data/`
  Python scripts                   `python/`
  MySQL queries                    `MySQL/`
  Power BI dashboard               `powerBI/`
  Business Insights Report         `Report/`
  EDA chart screenshots            `Screenshot/`

## 13. Repository Structure

``` text
STRIDE-Sales-Analytics/
│
├── BRD/
│   └── STRIDE_Retail_Sales_Analytics_BRD.pdf
│
├── data/
│   ├── STRIDE_Sales_Data_1000_Rows.csv
│   └── STRIDE_Cleaned_Data.csv
│
├── MySQL/
│   └── Stride_sales.sql
│
├── powerBI/
│   └── Stride_Dashboard.pbix
│
├── python/
│   ├── inspection and cleaning.py
│   └── visualization.py
│
├── Report/
│   └── STRIDE_Business_Insights_Report_Final.pdf
│
├── Screenshot/
│   └── [10 EDA chart images]
│
├── .gitignore
└── README.md
```

------------------------------------------------------------------------

## 14. Author & Project Link

**GitHub:** [Niraj Pardeshi](https://github.com/nirajpardeshi143-ui)

**Project Repository:** [STRIDE -- Retail Sales
Analytics](https://github.com/nirajpardeshi143-ui/STRIDE-Sales-Analytics)

------------------------------------------------------------------------

*This project was created for practical Data Analyst portfolio
development and demonstrates an end-to-end workflow using Python, MySQL,
and Power BI.*
