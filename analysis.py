import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("sales_data.csv")

print("SALES DATA")
print(df)

print("\nSUMMARY STATISTICS")
print(df.describe())

# ----------------------------------------
# 1. Sales by Month
# ----------------------------------------

monthly_sales = df.groupby("Month")["Sales"].sum()

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June"
]

monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.grid(True)

plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()


# ----------------------------------------
# 2. Sales by Product Category
# ----------------------------------------

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")

plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Sales ($)")

plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()


# ----------------------------------------
# 3. Sales by Region
# ----------------------------------------

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales ($)")

plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()


# ----------------------------------------
# Business Insights
# ----------------------------------------

print("\nBUSINESS INSIGHTS")
print("Highest-selling category:", category_sales.idxmax())
print("Highest-performing region:", region_sales.idxmax())
print("Highest-sales month:", monthly_sales.idxmax())
