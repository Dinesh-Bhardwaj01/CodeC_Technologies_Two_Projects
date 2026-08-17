import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sales_data.csv", parse_dates=["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Profit Margin:", df["Profit"].sum()/df["Sales"].sum())

monthly = df.groupby("Month", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum"))
product = df.groupby("Product", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales", ascending=False)
region = df.groupby("Region", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales", ascending=False)

monthly.plot(x="Month", y="Sales", figsize=(12,5), title="Monthly Sales Trend")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig("reports/monthly_sales_trend.png", dpi=160)
plt.close()

product.plot.bar(x="Product", y="Sales", figsize=(10,5), title="Sales by Product")
plt.tight_layout()
plt.savefig("reports/product_sales.png", dpi=160)
plt.close()

print("\nTop products:")
print(product.head(5).to_string(index=False))
print("\nRegional performance:")
print(region.to_string(index=False))
