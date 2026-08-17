# Sales Performance Analysis

## Objective
Analyze historical sales data to identify trends, seasonal patterns, regional performance, product performance, and profitability.

## Tools
- Excel
- Power BI (recommended for interactive dashboard)

## Dataset
`data/sales_data.csv` contains 5,000 transaction-level records covering January 2024 to December 2025.

## KPIs
- Total Sales: 2,156,560.51
- Total Profit: 492,887.51
- Total Orders: 5,000
- Total Quantity: 12,087
- Profit Margin: 22.86%

## Key findings from the generated dataset
- Highest-sales product: Laptop
- Highest-sales region: West
- Best sales month: 2025-10
- Peak monthly sales: 127,363.28

## Power BI dashboard
Import `data/sales_data.csv` into Power BI and create:
1. KPI cards: Total Sales, Total Profit, Orders, Quantity, Profit Margin.
2. Line chart: Sales by Month.
3. Bar chart: Sales by Product.
4. Bar chart/map: Sales by Region.
5. Donut: Sales by Channel.
6. Slicers: Date, Region, Product, Channel.
7. Forecast: Use the Analytics pane on the monthly sales line chart.

Suggested DAX:
```DAX
Total Sales = SUM(Sales[Sales])
Total Profit = SUM(Sales[Profit])
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
Total Quantity = SUM(Sales[Quantity])
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
```

## Files
- `data/sales_data.csv` - source dataset
- `Sales_Performance_Analysis.xlsx` - Excel analysis/dashboard workbook
- `src/sales_analysis.py` - reproducible analysis script
