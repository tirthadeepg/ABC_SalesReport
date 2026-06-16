import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ABC_SalesReport.csv")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

region_sales = df.groupby("Region")["Revenue"].sum()

salesperson_sales = (
    df.groupby("Salesperson")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

category_units = (
    df.groupby("Category")["Quantity"]
    .sum()
)

product_sales = (
    df.groupby("Product")["Revenue"]
    .sum()
)

total_revenue = df["Revenue"].sum()
total_orders = len(df)

plt.figure(figsize=(14,8))

plt.suptitle(
    f"ABC Company Sales Dashboard\n"
    f"Total Revenue: ₹{total_revenue:,.0f} | "
    f"Total Orders: {total_orders}",
    fontsize=16
)


plt.subplot(2,2,1)

plt.bar(
    region_sales.index,
    region_sales.values
)

plt.title("Revenue by Region")
plt.ylabel("Revenue")

plt.subplot(2,2,2)

plt.bar(
    salesperson_sales.index,
    salesperson_sales.values
)

plt.title("Revenue by Salesperson")
plt.ylabel("Revenue")

plt.subplot(2,2,3)

plt.bar(
    category_units.index,
    category_units.values
)

plt.title("Units Sold by Category")
plt.ylabel("Units Sold")

plt.subplot(2,2,4)

plt.bar(
    product_sales.index,
    product_sales.values
)

plt.title("Revenue by Product")
plt.ylabel("Revenue")

plt.tight_layout(rect=[0,0,1,0.93])

plt.show()
print("\n========== SALES SUMMARY ==========")

print(f"Total Orders Processed : {total_orders}")

print(f"Total Revenue Generated : ₹{total_revenue:,.2f}")

print(f"Best Performing Region : {region_sales.idxmax()}")

print(f"Top Salesperson : {salesperson_sales.idxmax()}")

print(f"Highest Revenue Product : {product_sales.idxmax()}")

print(f"Most Sold Category : {category_units.idxmax()}")

print("===================================")
