# E-Commerce Data Analysis

**Day 55 (Advanced) of 60** - 10-Day Consolidation Phase

## Project Overview
Advanced pandas practice analyzing e-commerce data across multiple datasets with data cleaning, merging, and complex business analysis.

## Features
- Multi-file data loading (customers, orders, products)
- Data quality checks and cleaning
- Missing value handling
- Duplicate removal
- DataFrame merging with foreign keys
- Revenue analysis by multiple dimensions
- Customer behavior analysis
- Cancellation rate calculation
- Export all analysis results to CSV

## Technologies Used
- Python 3
- pandas
- datetime

## Project Structure
```
ecommerce-data-analysis/
├── data/
│   ├── customers.csv          # Customer information
│   ├── orders.csv              # Order transactions
│   ├── products.csv            # Product catalog
│   └── analysis/               # Output folder
│       ├── revenue_by_product.csv
│       ├── revenue_by_category.csv
│       ├── revenue_by_country.csv
│       ├── top_five_customers.csv
│       ├── monthly_revenue.csv
│       ├── cancellation_rate.csv
│       └── average_order_by_country.csv
├── analysis.py                 # Main analysis program
└── README.md
```

## Analyses Performed

1. **Revenue by Product** - Total sales per product (completed orders only)
2. **Revenue by Category** - Total sales per category (completed orders only)
3. **Revenue by Country** - Total sales per country (completed orders only)
4. **Top 5 Customers** - Highest spending customers by total purchases
5. **Monthly Revenue Trend** - Sales totals by month
6. **Cancellation Rate** - Percentage of cancelled orders per product
7. **Average Order Value** - Mean order value by country

## Data Cleaning Steps

- Filled missing cities with "Unknown"
- Filled missing join dates with "2023-01-01"
- Standardized emails to lowercase
- Removed duplicate customer records
- Removed orphaned orders (invalid customer_id)
- Removed orphaned orders (invalid product_id)

## How to Run
```bash
python analysis.py
```

## What I Learned

### New pandas Skills
- DataFrame merging with multiple joins
- Handling missing values (`.fillna()`, `.isna()`)
- Removing duplicates (`.drop_duplicates()`)
- Lambda functions with `.apply()`
- Complex filtering with multiple conditions
- Custom aggregations with lambda
- Filtering DataFrames based on another DataFrame (`.isin()`)

### Advanced Analysis
- Multi-dataset relationships
- Data cleaning workflows
- Business metric calculations
- Percentage calculations in groupby

## Key Challenges Solved

- Merging 3 datasets with foreign key relationships
- Calculating cancellation rates per product
- Filtering completed orders for revenue analysis
- Handling messy data (missing values, duplicates, case inconsistency)
- Converting date columns to proper datetime format
- Creating monthly periods from dates

## Skills Practiced

- Data cleaning and validation
- Multi-table data merging
- Complex aggregations
- Business analysis with pandas
- CSV file operations
- Lambda functions
- Conditional filtering

---

**Repository:** [github.com/jandaghi14/ecommerce-data-analysis](https://github.com/jandaghi14/ecommerce-data-analysis)  
**Date Completed:** December 18, 2025  
**Difficulty:** Advanced pandas practice