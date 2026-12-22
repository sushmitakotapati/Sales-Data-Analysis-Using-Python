# Sales Data Analysis Using Python

## Project Overview
This project focuses on analyzing sales data using Python to identify business trends, product performance, regional sales patterns, and profitability insights.

The analysis is performed using the Sample Superstore dataset.

## Objectives
- Analyze overall sales and profit.
- Identify monthly sales trends.
- Find the top 10 products based on sales.
- Analyze sales performance across cities.
- Compare category-wise and sub-category-wise sales.
- Evaluate regional sales performance.
- Generate meaningful visualizations and business insights.

## Technologies Used
- Python 3
- Pandas
- NumPy
- Matplotlib
- Visual Studio Code

## Dataset Information
**Dataset:** Sample Superstore Dataset

The dataset contains 9,994 records and 21 original columns, including:
- Order Date
- Ship Date
- Customer Information
- City and Region
- Product Category
- Sales
- Quantity
- Discount
- Profit

## Data Preprocessing
- Loaded the dataset using Pandas.
- Checked missing values and duplicate records.
- Converted order and shipping dates into datetime format.
- Created Year, Month, and Year_Month columns.
- Prepared the cleaned dataset for analysis.

## Analysis Performed
1. Dataset overview and data quality analysis.
2. Monthly sales trend analysis.
3. Top 10 products by sales.
4. Top 10 cities by sales.
5. Category-wise sales analysis.
6. Sub-category-wise sales analysis.
7. Profitability analysis.
8. Region-wise sales analysis.

## Key Findings
| Metric | Result |
|---|---:|
| Total Records | 9,994 |
| Total Sales | 2,297,200.86 |
| Total Profit | 286,397.02 |
| Average Profit | 28.66 |
| Highest Sales Month | November 2017 |
| Highest Sales City | New York City |
| Highest Sales Category | Technology |
| Highest Sales Region | West |

### Additional Insights
- Technology recorded the highest category-wise sales.
- New York City generated the highest city-wise sales.
- Canon imageCLASS 2200 Advanced Copier was the top product by sales.
- The West region recorded the highest regional sales.
- November 2017 was the strongest month in the dataset.

## Visualizations
The project generates six visualizations:

1. Monthly Sales Trend (`monthly_sales.png`)
2. Top 10 Products by Sales (`top_products.png`)
3. Top 10 Cities by Sales (`city_sales.png`)
4. Category-wise Sales (`category_sales.png`)
5. Category-wise Profit (`category_profit.png`)
6. Region-wise Sales (`region_sales.png`)

## Project Files
- `sales_analysis.py` – Main Python analysis script.
- `Sample - Superstore.csv` – Original dataset.
- `cleaned_sales_data.csv` – Cleaned dataset.
- `monthly_sales.csv` – Monthly sales summary.
- `top_products.csv` – Top products summary.
- `city_sales.csv` – City-wise sales summary.
- `category_sales.csv` – Category-wise sales summary.
- PNG files – Generated data visualizations.

## How to Run the Project

### 1. Install Required Libraries
```bash
pip install pandas numpy matplotlib
```

### 2. Run the Python Script
```bash
python sales_analysis.py
```

### 3. View Results
The script displays the analysis results, generates six charts, and exports the summarized CSV files.

## Conclusion
This project demonstrates how Python-based data analysis can transform raw sales data into useful business insights. Pandas is used for data manipulation, NumPy for numerical operations, and Matplotlib for visualization.

The findings help understand sales trends, product performance, category contributions, regional patterns, and profitability.

---

**Project:** Sales Data Analysis Using Python  
**Tools:** Python, Pandas, NumPy, Matplotlib
