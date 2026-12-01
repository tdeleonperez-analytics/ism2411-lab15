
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