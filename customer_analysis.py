import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("sales_data.csv")
customers = pd.read_csv("customer_data.csv")

data = pd.merge(sales, customers, on="CustomerID")

print("Total Revenue:", data["Sales"].sum())
print("Average Sales:", data["Sales"].mean())
print("Highest Sale:", data["Sales"].max())

top_customer = data.groupby("CustomerName")["Sales"].sum()
print("\nTop Customers:")
print(top_customer.sort_values(ascending=False))

pivot = pd.pivot_table(
    data,
    values="Sales",
    index="Region",
    aggfunc="sum"
)

print("\nSales by Region:")
print(pivot)

data.groupby("Region")["Sales"].sum().plot(kind="bar")
plt.title("Sales by Region")
plt.savefig("chart1.png")
plt.close()

data.groupby("Product")["Sales"].sum().plot(kind="pie", autopct="%1.1f%%")
plt.title("Product Sales Distribution")
plt.ylabel("")
plt.savefig("chart2.png")
plt.close()

print("\nCharts created successfully!")