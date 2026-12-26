import pandas as pd
import matplotlib.pyplot as plt

# Cleaned data load karna (ye file stride_pandas.py ne export ki thi)
df = pd.read_csv("STRIDE_Cleaned_Data.csv")

# Monthly data ki taiyari (chart 1 aur 2 ke liye)
monthly = df.groupby(
    ["Order_Year", "Order_Month", "Order_Month_Name"]
).agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order_ID": "nunique"
}).reset_index()

monthly = monthly.sort_values("Order_Month")


# Phase 6: Visualization

# 1. Monthly Sales Trend
plt.figure(figsize=(10, 5))

plt.plot(
    monthly["Order_Month_Name"],
    monthly["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Monthly Profit Trend
plt.figure(figsize=(10, 5))

plt.plot(
    monthly["Order_Month_Name"],
    monthly["Profit"],
    marker="o"
)

plt.title("Monthly Profit Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Category Performance
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 4. Product Performance
product_sales = df.groupby("Product_Name")["Sales"].sum().sort_values()

plt.figure(figsize=(10, 6))
plt.barh(product_sales.index, product_sales.values)

plt.title("Sales by Product")
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

# 5. Regional Performance
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(region_sales.index, region_sales.values)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 6. City Performance
city_sales = df.groupby("City")["Sales"].sum().sort_values()

plt.figure(figsize=(10, 7))
plt.barh(city_sales.index, city_sales.values)

plt.title("Sales by City")
plt.xlabel("Total Sales")
plt.ylabel("City")
plt.tight_layout()
plt.show()

# 7. Customer Segment Analysis
customer_segment_sales = df.groupby("Customer_Segment")["Sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(customer_segment_sales.index, customer_segment_sales.values)

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 8. Sales Channel Analysis
sales_channel = df.groupby("Sales_Channel")["Sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(sales_channel.index, sales_channel.values)

plt.title("Sales by Sales Channel")
plt.xlabel("Sales Channel")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()

# 9: Profit by Discount Level

discount_profit = df.groupby("Discount")["Profit"].sum()

plt.figure(figsize=(10, 5))
plt.bar(
    discount_profit.index * 100,
    discount_profit.values
)

plt.title("Profit by Discount Level")
plt.xlabel("Discount (%)")
plt.ylabel("Total Profit")

plt.xticks(
    discount_profit.index * 100,
    [f"{int(value * 100)}%" for value in discount_profit.index]
)

plt.tight_layout()
plt.show()

# 10. Order Status Analysis
order_status_analysis = df.groupby("Order_Status")["Order_ID"].nunique()

plt.figure(figsize=(8, 5))
plt.bar(order_status_analysis.index, order_status_analysis.values)

plt.title("Orders by Status")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()