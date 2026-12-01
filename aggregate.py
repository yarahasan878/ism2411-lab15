# Reflection

# 1. I think the charts are easy to understand because
# they have clear titles and labels. I could also add
# exact values to make the results easier to read.

# 2. The printed results show the highest revenue region,
# the peak month compared to the average, and the typical
# order size.

# 3. The hardest part for me was organizing the data
# and saving the charts in the correct folder.
# Once I understood the steps, it became easier.


import pandas as pd

# Exercise 1
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["avo"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("avo", ascending=False))

by_region = (df.groupby("region")["revenue"].sum()
             .reset_index().sort_values("revenue", ascending=False))

print(by_region)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="skyblue")# i tried to do the color box thingy but it didn' work so i just typed in the color
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Exercise 2

by_month = df.groupby("month")["revenue"].sum()
by_month = by_month.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))
plt.plot(by_month.index, by_month.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak = by_month.idxmax()
average = by_month.mean()
percentage = (by_month.max() - average) / average * 100

print("Peak month:", peak)
print("Percentage above average:", percentage)

# Exercise 3

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="purple", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())
print("Skewness:", df["revenue"].skew())

# Exercise 4 

orders = df.groupby("region")["order_id"].count()

plt.figure(figsize=(10, 5))
plt.bar(orders.index, orders.values, color="orange")
plt.title("Number of Orders by Region")
plt.xlabel("Region")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# Exercise 5 

import seaborn as sns

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# I noticed that Seaborn makes the chart look
# cleaner and easier to read.

# Exercise 6

summary = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

summary["avo"] = summary["revenue"] / summary["order_id"]

print(summary)

print("Most orders:", summary.loc[summary["order_id"].idxmax(), "region"])

print("Highest average order value:", summary.loc[summary["avo"].idxmax(), "region"])

# Exercise 7: Tidy-up
# I added headings and business questions before
# each chart to keep my code organized.