# ---SELF REFLECTION QUESTIONS ---
#1) Yes, if someone who hasn't seen the data before, they would be able to understand the insights from the visualizations. The charts are clear and labeled appropriately, making it easy to interpret the information presented.
#2) Q1 - 



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#EXCERCISE 1: Q1 - Revenue By Region
df = pd.read_csv("data/clean_sales.csv")
df["month"] = pd.to_datetime(df["order_date"]).dt.month
regionRev = df.groupby("region")["revenue"].sum().reset_index()
regionRev = regionRev.sort_values("revenue", ascending=False)

fig, ax = plt.subplots(figsize = (8, 5))
ax.bar(regionRev["region"], regionRev["revenue"], color="green")
ax.set_title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue')
plt.tight_layout
plt.savefig("charts/q1_region.png", dpi=150)
plt.show()

print()
#EXCERCISE 2: Q2 - Monthly Revenue Trend

monthlyRev = df.groupby("month")["revenue"].sum().reset_index()
fig, ax = plt.subplots(figsize = (10, 6))
plt.plot(monthlyRev['month'], monthlyRev['revenue'], marker="x", linewidth=2, color="red")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly.png", dpi=150)
plt.show()

print()
#EXCERCISE 3: Q3 - Order Size Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=30, kde=True, color="purple")
plt.title("Order Size Distribution")
plt.xlabel("Revenue")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
# The distribution is right-skewed, as the mean is greater than the median. This indicates that there are some high-value orders that are pulling the average up, while most orders are of lower value.
# For business analysts, this means that while the average order value may seem high, the typical order is actually lower. This insight can help in making pricing and marketing decisions, as it highlights the importance of targeting the majority of customers who place smaller orders, rather than focusing solely on high-value customers.

print()
#EXCERCISE 4: Q4 - Revenue per Product Category by Region
revByCategoryRegion = df.groupby(["region", "product_category"])["revenue"].sum().reset_index()
plt.figure(figsize=(12, 6))
sns.barplot(data=revByCategoryRegion, x="region", y="revenue", hue="product_category")
plt.title("Revenue per Product Category by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.legend(title="Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# We should use a bar chart because it allows for easy comparison of revenue across different product categories within each region. The grouped bar chart format makes it clear how each category contributes to the total revenue in each region, facilitating better decision-making regarding product focus and marketing strategies.

print()
#EXCERCISE 5: Seaborn Version
fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=regionRev, x="region", y="revenue")
plt.tight_layout()
plt.show()  
# Using the Seaborn version, it's easier to create aesthetically pleasing and informative visualizations with less code. 

print()
#EXCERCISE 6: Multiple Aggregations
region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count"),
    )
    .reset_index()
)
print(region_summary)
# South region has the most orders. 
# West has the highest average order value at $1,200.00.

print()
#EXCERCISE 7: Notebook Tidy-Up
# ?