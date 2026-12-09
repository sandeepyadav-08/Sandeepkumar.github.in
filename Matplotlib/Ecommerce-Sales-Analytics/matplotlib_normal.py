from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Locate the cleaned dataset created by the Pandas project
project_root = Path(__file__).resolve().parents[2]
cleaned_file = (
    project_root
    / "Pandas"
    / "Ecommerce-Sales-Analytics"
    / "Ecommerce_Sales_Analytics_Cleaned.xlsx"
)

if not cleaned_file.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {cleaned_file}\n"
        "Run the Pandas cleaning script first to generate "
        "'Ecommerce_Sales_Analytics_Cleaned.xlsx'."
    )

data = pd.read_excel(cleaned_file)

if data.empty:
    raise ValueError("The cleaned dataset is empty.")

# Validate columns required by the normal analysis.
required_columns = [
    "Category",
    "Payment_Mode",
    "Unit_Price",
    "Sales",
    "Profit",
    "Order_Date",
    "Product",
    "City",
    "Sales_Channel",
    "Customer_Segment",
    "Order_Status",
]
missing_columns = sorted(set(required_columns) - set(data.columns))

if missing_columns:
    raise ValueError(
        "The cleaned dataset is missing required columns: "
        + ", ".join(missing_columns)
    )

# Confirm that chart measures contain numeric values.
numeric_columns = ["Unit_Price", "Sales", "Profit"]
non_numeric_columns = [
    column for column in numeric_columns
    if not pd.api.types.is_numeric_dtype(data[column])
]

if non_numeric_columns:
    raise TypeError(
        "These columns must contain numeric values: "
        + ", ".join(non_numeric_columns)
    )

# Parse dates once and stop with a clear message if any are invalid.
parsed_dates = pd.to_datetime(data["Order_Date"], errors="coerce")

if parsed_dates.isna().any():
    invalid_count = int(parsed_dates.isna().sum())
    raise ValueError(
        f"Order_Date contains {invalid_count} missing or invalid date values."
    )

data["Order_Date"] = parsed_dates


# Category-wise Sales

category_sales = data.groupby("Category")["Sales"].sum()

print("Category-wise Sales:")
print(category_sales)

plt.bar(category_sales.index, category_sales.values)

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# Payment Mode-wise Sales

payment_sales = data.groupby("Payment_Mode")["Sales"].sum()

print("Payment Mode-wise Sales:")
print(payment_sales)

plt.bar(payment_sales.index, payment_sales.values)

plt.title("Payment Mode-wise Sales")
plt.xlabel("Payment Mode")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# Unit Price vs Sales

print("Unit Price vs Sales:")
print(data[["Unit_Price", "Sales"]].describe())

plt.scatter(data["Unit_Price"], data["Sales"])

plt.title("Unit Price vs Sales")
plt.xlabel("Unit Price")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# Profit Distribution

print("Profit Distribution:")
print(data["Profit"].describe())

plt.hist(data["Profit"], bins=20)

plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()


# Monthly Sales Trend

monthly_sales = data.groupby(
    data["Order_Date"].dt.to_period("M")
)["Sales"].sum()

print("Monthly Sales Trend:")
print(monthly_sales)

plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Monthly Sales vs Profit

monthly_performance = data.groupby(
    data["Order_Date"].dt.to_period("M")
)[["Sales", "Profit"]].sum()

print("Monthly Sales vs Profit:")
print(monthly_performance)

plt.plot(monthly_performance.index.astype(str), monthly_performance["Sales"], marker="o", label="Sales")
plt.plot(monthly_performance.index.astype(str), monthly_performance["Profit"], marker="s", label="Profit")

plt.title("Monthly Sales vs Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()


# Top 10 Products by Sales

top_products = data.groupby("Product")["Sales"].sum().nlargest(10)

print("Top 10 Products by Sales:")
print(top_products)

plt.bar(top_products.index, top_products.values)

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Category-wise Profit

category_profit = data.groupby("Category")["Profit"].sum()

print("Category-wise Profit:")
print(category_profit)

plt.bar(category_profit.index, category_profit.values)

plt.title("Category-wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()


# Category-wise Sales vs Profit

category_comparison = data.groupby("Category")[["Sales", "Profit"]].sum()

print("Category-wise Sales vs Profit:")
print(category_comparison)

category_comparison.plot(kind="bar")

plt.title("Category-wise Sales vs Profit")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()


# Category-wise Profit Margin

category_margin = (
    data.groupby("Category")["Profit"].sum()
    / data.groupby("Category")["Sales"].sum()
) * 100

print("Category-wise Profit Margin:")
print(category_margin.round(2))

plt.bar(category_margin.index, category_margin.values)

plt.title("Category-wise Profit Margin")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")
plt.tight_layout()
plt.show()


# Top 10 Cities by Sales

top_cities = data.groupby("City")["Sales"].sum().nlargest(10)

print("Top 10 Cities by Sales:")
print(top_cities)

plt.bar(top_cities.index, top_cities.values)

plt.title("Top 10 Cities by Sales")
plt.xlabel("City")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Sales Channel-wise Sales

channel_sales = data.groupby("Sales_Channel")["Sales"].sum()

print("Sales Channel-wise Sales:")
print(channel_sales)

plt.bar(channel_sales.index, channel_sales.values)

plt.title("Sales Channel-wise Sales")
plt.xlabel("Sales Channel")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# Customer Segment-wise Sales

segment_sales = data.groupby("Customer_Segment")["Sales"].sum()

print("Customer Segment-wise Sales:")
print(segment_sales)

plt.bar(segment_sales.index, segment_sales.values)

plt.title("Customer Segment-wise Sales")
plt.xlabel("Customer Segment")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# Order Status Distribution

order_status = data["Order_Status"].value_counts()

print("Order Status Distribution:")
print(order_status)

plt.bar(order_status.index, order_status.values)

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()
