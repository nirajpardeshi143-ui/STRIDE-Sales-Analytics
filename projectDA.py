import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Phase 1: Data Loading & Inspection

df = pd.read_csv("STRIDE_Sales_Data_1000_Rows.csv")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())


# Phase 2: Data Cleaning

# 1. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Data Types
print("\nData Types:")
print(df.dtypes)

# 4. Categorical Inspection
categorical_cols = [
    "Customer_Segment", "City", "Region",
    "Sales_Channel", "Product_Name", "Category",
    "Payment_Method", "Order_Status"
]

for col in categorical_cols:
    print(f"\n{col}:")
    print(df[col].unique())

# 5. Discount Inspection
print("\nDiscount Values:")
print(df["Discount"].unique())

# 6. Discount Conversion
df["Discount"] = df["Discount"].str.rstrip("%").astype(float) / 100.0

print("\nConverted Discount:")
print(df["Discount"].unique())
print(df["Discount"].dtype)

# 7. Order Date Conversion
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("\nOrder Date Data Type:")
print(df["Order_Date"].dtype)

# 8. Payment Method Standardization
df["Payment_Method"] = df["Payment_Method"].replace("Upi", "UPI")

print("\nUpdated Payment Methods:")
print(df["Payment_Method"].unique())

# 9. Cleaning Verification
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

print("\nData Types After Cleaning:")
print(df.dtypes)


# Phase 3: Data Validation

# 1. Order ID Validation
print("\nOrder ID Validation:")

print("Missing Order_ID:", df["Order_ID"].isnull().sum())
print("Duplicate Order_ID:", df["Order_ID"].duplicated().sum())

# 2. Profit Validation
print("\nProfit Validation:")

df["Calculated_Profit"] = df["Sales"] - df["Cost"]

df["Is_Match"] = np.isclose(
    df["Profit"],
    df["Calculated_Profit"],
    rtol=0,
    atol=0.01
)

print(df["Is_Match"].value_counts())

print("\nProfit Mismatch Records:")
print(df[~df["Is_Match"]].head())

# 3. Quantity Validation
print("\nQuantity Validation:")

print("Missing Quantity:", df["Quantity"].isnull().sum())
print("Zero or Negative Quantity:", (df["Quantity"] <= 0).sum())

# 4. Financial Validation
print("\nFinancial Validation:")

financial_cols = [
    "Sales", "Cost", "Profit", "Unit_Price", "Shipping_Cost"
]

print("Missing Values:")
print(df[financial_cols].isnull().sum())

print("\nNegative Values:")
print((df[financial_cols] < 0).sum())

invalid = df[(df[financial_cols] < 0).any(axis=1)]

print("\nInvalid Records:", len(invalid))
print(invalid[financial_cols])

# 5. Date Validation
print("\nDate Validation:")

print("Minimum Order_Date:", df["Order_Date"].min())
print("Maximum Order_Date:", df["Order_Date"].max())

outside_2025 = df[df["Order_Date"].dt.year != 2025]

print("\nRecords Outside 2025:", len(outside_2025))
print(outside_2025)


# Phase 4: Feature Engineering

# 1. Date Features
df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Month_Name"] = df["Order_Date"].dt.month_name()

print("\nDate Features:")
print(df[["Order_Date", "Order_Year", "Order_Month", "Order_Month_Name"]].head())

# 2. Column Verification
new_cols = ["Order_Year", "Order_Month", "Order_Month_Name"]

print("\nColumn Verification:")
print([col in df.columns for col in new_cols])

print("\nFeature Data Types:")
print(df[new_cols].dtypes)

print("\nMissing Values in New Features:")
print(df[new_cols].isnull().sum())

print("\nUnique Years:")
print(df["Order_Year"].unique())

print("\nUnique Months:")
print(df["Order_Month"].sort_values().unique())

print("\nUnique Month Names:")
print(df["Order_Month_Name"].unique())

# 3. Final Data Preparation
df.drop(columns=["Calculated_Profit", "Is_Match"], inplace=True)

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nFinal Dataset Columns:")
print(df.columns)

print("\nFinal Data Types:")
print(df.dtypes)


# Phase 5: EDA

# 1. Category Performance
print("\nCategory Performance:")
print(
    df.groupby("Category").agg({
        "Sales": "sum",
        "Profit": "sum",
        "Quantity": "sum",
        "Order_ID": "nunique"
    })
)

# 2. Product Performance
print("\nProduct Performance:")
print(
    df.groupby("Product_Name").agg({
        "Sales": "sum",
        "Profit": "sum",
        "Quantity": "sum",
        "Order_ID": "nunique"
    })
)

# 3. Regional Performance
print("\nRegional Performance:")
print(
    df.groupby("Region").agg({
        "Sales": "sum",
        "Profit": ["sum", "mean"],
        "Order_ID": "nunique"
    })
)

# 4. City Performance
print("\nCity Performance:")
print(
    df.groupby("City").agg({
        "Sales": "sum",
        "Profit": "sum",
        "Order_ID": "nunique"
    })
)

# 5. Customer Segment Analysis
print("\nCustomer Segment Analysis:")
print(
    df.groupby("Customer_Segment").agg({
        "Sales": "sum",
        "Profit": "sum",
        "Order_ID": "nunique",
        "Quantity": "sum"
    })
)

# 6. Sales Channel Analysis
print("\nSales Channel Analysis:")
print(
    df.groupby("Sales_Channel").agg({
        "Sales": ["sum", "mean"],
        "Profit": "sum",
        "Order_ID": "nunique"
    })
)

# 7. Discount Analysis
print("\nDiscount Analysis:")
print(
    df.groupby("Discount").agg({
        "Sales": "sum",
        "Profit": ["sum", "mean"],
        "Order_ID": "nunique"
    })
)

# 8. Order Status Analysis
print("\nOrder Status Analysis:")

status = df.groupby("Order_Status").agg({
    "Order_ID": "nunique",
    "Sales": "sum",
    "Profit": "sum"
})

status["Percentage_of_Total_Orders"] = (
    status["Order_ID"] / df["Order_ID"].nunique() * 100
)

print(status)

# 9. Monthly Sales & Profit Analysis
print("\nMonthly Sales & Profit Analysis:")

monthly = df.groupby(
    ["Order_Year", "Order_Month", "Order_Month_Name"]
).agg({
    "Sales": "sum",
    "Profit": "sum",
    "Order_ID": "nunique"
}).reset_index()

monthly = monthly.sort_values("Order_Month")

print(monthly)

# 10. Overall Business Summary
print("\nOverall Business Summary:")

total_orders = df["Order_ID"].nunique()
total_sales = df["Sales"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

print("Total Orders          :", total_orders)
print("Total Sales           :", total_sales)
print("Total Cost            :", total_cost)
print("Total Profit          :", total_profit)
print("Overall Profit Margin :", f"{total_profit / total_sales * 100:.2f}%")
print("Total Quantity Sold   :", total_quantity)
print("Average Order Value   :", total_sales / total_orders)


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


# Phase 7: Finalization

# 1. Final Dataset Verification
print("\nFinal Dataset Verification:")

print(
    df.shape,
    df.isnull().sum().sum(),
    df.duplicated().sum(),
    df.dtypes,
    df.columns.tolist()
)

# 2. Export Cleaned CSV
df.to_csv("STRIDE_Cleaned_Data.csv", index=False)

print("\nCleaned CSV exported successfully!")

# 3. Verify Exported CSV
df_check = pd.read_csv(
    "STRIDE_Cleaned_Data.csv",
    parse_dates=["Order_Date"]
)

print("\nExported CSV Verification:")

print(
    df_check.shape,
    df_check.columns.tolist(),
    df_check.isnull().sum().sum(),
    df_check.duplicated().sum(),
    df_check.dtypes
)
