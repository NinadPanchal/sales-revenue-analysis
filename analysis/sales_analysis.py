import pandas as pd
import matplotlib.pyplot as plt

# Load data 
df = pd.read_csv("/Users/ninad/Coding/sales-revenue-analysis/data/sales_data.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Create metrics
df["revenue"] = df["quantity"] * df["price"]
df["profit"] = df["revenue"] - (df["quantity"] * df["cost"])

print("Total Revenue:", df["revenue"].sum())
print("Total Profit:", df["profit"].sum())

# Monthly revenue
df["month"] = df["date"].dt.strftime("%Y-%m")
monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

# Plot
plt.figure(figsize=(8,5))

bars = plt.bar(
    monthly_revenue.index,
    monthly_revenue.values,
    color=["#4F46E5", "#22C55E", "#F97316"]
)

plt.title("Monthly Revenue Trend", fontsize=14 , fontweight='bold')
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation = 0)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.0f}",
        ha = "center",
        va = "bottom",
        fontsize=10
    )

plt.grid(axis = 'y', linestyle="--",alpha=0.6)

plt.tight_layout()
plt.show()