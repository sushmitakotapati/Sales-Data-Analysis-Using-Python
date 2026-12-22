
# ============================================================
# PROJECT: SALES DATA ANALYSIS USING PYTHON
# Tools: Python, Pandas, NumPy, Matplotlib
# Dataset: Sample Superstore Sales Dataset
# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. PROJECT DIRECTORY AND DATASET LOADING
# ------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(BASE_DIR, "Sample - Superstore.csv")

df = pd.read_csv(file_path, encoding="cp1252")

print("=" * 60)
print("SALES DATA ANALYSIS USING PYTHON")
print("=" * 60)

print("\n1. DATASET OVERVIEW")
print("-" * 40)

print("First Five Records:")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# ------------------------------------------------------------
# 2. DATA QUALITY ANALYSIS
# ------------------------------------------------------------

print("\n2. DATA QUALITY ANALYSIS")
print("-" * 40)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

# ------------------------------------------------------------
# 3. DATA CLEANING
# ------------------------------------------------------------

print("\n3. DATA CLEANING")
print("-" * 40)

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)

# Remove exact duplicate rows if present
df = df.drop_duplicates().copy()

# Check missing values
print("Missing values after cleaning:", df.isnull().sum().sum())

# Create year and month columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Year_Month"] = df["Order Date"].dt.to_period("M")

print("Date conversion completed.")
print("Cleaned Dataset Shape:", df.shape)

# ------------------------------------------------------------
# 4. MONTHLY SALES ANALYSIS
# ------------------------------------------------------------

print("\n4. MONTHLY SALES ANALYSIS")
print("-" * 40)

monthly_sales = df.groupby("Year_Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales.round(2))

best_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

print("\nHighest Sales Month:", best_month)
print("Highest Monthly Sales:", round(monthly_sales.max(), 2))

print("\nLowest Sales Month:", lowest_month)
print("Lowest Monthly Sales:", round(monthly_sales.min(), 2))

# ------------------------------------------------------------
# 5. TOP-SELLING PRODUCTS
# ------------------------------------------------------------

print("\n5. TOP-SELLING PRODUCTS")
print("-" * 40)

product_sales = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Products by Sales:")
print(product_sales.head(10).round(2))

print("\nBest-Selling Product:", product_sales.idxmax())

# ------------------------------------------------------------
# 6. CITY-WISE SALES ANALYSIS
# ------------------------------------------------------------

print("\n6. CITY-WISE SALES ANALYSIS")
print("-" * 40)

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Cities by Sales:")
print(city_sales.head(10).round(2))

print("\nHighest Sales City:", city_sales.idxmax())

# ------------------------------------------------------------
# 7. CATEGORY-WISE SALES ANALYSIS
# ------------------------------------------------------------

print("\n7. CATEGORY-WISE SALES ANALYSIS")
print("-" * 40)

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCategory Sales:")
print(category_sales.round(2))

# ------------------------------------------------------------
# 8. SUB-CATEGORY ANALYSIS
# ------------------------------------------------------------

print("\n8. SUB-CATEGORY ANALYSIS")
print("-" * 40)

subcategory_sales = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Sub-Categories:")
print(subcategory_sales.head(10).round(2))

# ------------------------------------------------------------
# 9. PROFIT ANALYSIS
# ------------------------------------------------------------

print("\n9. PROFIT ANALYSIS")
print("-" * 40)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
average_profit = df["Profit"].mean()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Average Profit:", round(average_profit, 2))

category_profit = df.groupby("Category")["Profit"].sum()

print("\nCategory-wise Profit:")
print(category_profit.round(2))

# ------------------------------------------------------------
# 10. REGION-WISE SALES ANALYSIS
# ------------------------------------------------------------

print("\n10. REGION-WISE SALES ANALYSIS")
print("-" * 40)

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRegion-wise Sales:")
print(region_sales.round(2))

# ------------------------------------------------------------
# 11. DATA VISUALIZATION
# ------------------------------------------------------------

print("\n11. GENERATING VISUALIZATIONS")
print("-" * 40)

# Chart 1: Monthly Sales Trend
plt.figure(figsize=(12, 6))
monthly_sales.index = monthly_sales.index.astype(str)
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "monthly_sales.png"))
plt.show()

# Chart 2: Top 10 Products
plt.figure(figsize=(12, 6))
product_sales.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "top_products.png"))
plt.show()

# Chart 3: Top 10 Cities
plt.figure(figsize=(12, 6))
city_sales.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 Cities by Sales")
plt.xlabel("Sales")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "city_sales.png"))
plt.show()

# Chart 4: Category Sales
plt.figure(figsize=(8, 6))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "category_sales.png"))
plt.show()

# Chart 5: Category Profit
plt.figure(figsize=(8, 6))
category_profit.plot(kind="bar")
plt.title("Category-wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "category_profit.png"))
plt.show()

# Chart 6: Region-wise Sales
plt.figure(figsize=(8, 6))
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Region-wise Sales Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "region_sales.png"))
plt.show()

# ------------------------------------------------------------
# 12. EXPORT ANALYSIS RESULTS
# ------------------------------------------------------------

print("\n12. EXPORTING ANALYSIS RESULTS")
print("-" * 40)

monthly_sales.to_csv(
    os.path.join(BASE_DIR, "monthly_sales.csv"),
    header=["Sales"]
)

product_sales.head(10).to_csv(
    os.path.join(BASE_DIR, "top_products.csv"),
    header=["Sales"]
)

city_sales.head(10).to_csv(
    os.path.join(BASE_DIR, "city_sales.csv"),
    header=["Sales"]
)

category_sales.to_csv(
    os.path.join(BASE_DIR, "category_sales.csv"),
    header=["Sales"]
)

# Save cleaned dataset
df.to_csv(
    os.path.join(BASE_DIR, "cleaned_sales_data.csv"),
    index=False
)

# ------------------------------------------------------------
# 13. BUSINESS INSIGHTS
# ------------------------------------------------------------

print("\n13. BUSINESS INSIGHTS")
print("-" * 40)

print("1. Total sales:", round(total_sales, 2))

print("2. Total profit:", round(total_profit, 2))

print("3. Best-selling product:", product_sales.idxmax())

print("4. Highest sales city:", city_sales.idxmax())

print("5. Best-performing category:", category_sales.idxmax())

print("6. Highest sales region:", region_sales.idxmax())

print("7. Highest sales month:", best_month)

print("\n" + "=" * 60)
print("SALES DATA ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)
