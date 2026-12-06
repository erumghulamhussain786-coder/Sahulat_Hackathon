import pandas as pd
import matplotlib.pyplot as plt

# Load the CLEANED file (not the messy one)
df = pd.read_csv("output/payments_clean.csv", parse_dates=["paid_at"])

# ---------- CHART 1: Total money by payment method ----------
by_method = df.groupby("method")["amount_pkr"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
by_method.plot(kind="bar", color="steelblue")
plt.title("Total Payment Amount by Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Amount (PKR)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("output/chart1_method.png")
plt.close()

top_method = by_method.index[0]
share = by_method.iloc[0] / by_method.sum() * 100
print(f"Insight 1: {top_method} brings in the most money ({share:.1f}% of all payments).")

# ---------- CHART 2: Total money per month ----------
df["month"] = df["paid_at"].dt.to_period("M")
by_month = df.groupby("month")["amount_pkr"].sum()

plt.figure(figsize=(10, 5))
by_month.plot(kind="line", marker="o", color="green")
plt.title("Total Payments per Month")
plt.xlabel("Month")
plt.ylabel("Total Amount (PKR)")
plt.tight_layout()
plt.savefig("output/chart2_monthly.png")
plt.close()

best_month = by_month.idxmax()
print(f"Insight 2: {best_month} was the busiest month, with PKR {by_month.max():,.0f} in payments.")

# ---------- CHART 3: Distribution of amounts (without outliers) ----------
normal = df[df["is_outlier"] == False]

plt.figure(figsize=(8, 5))
plt.hist(normal["amount_pkr"], bins=30, color="orange", edgecolor="black")
plt.title("Distribution of Payment Amounts (outliers excluded)")
plt.xlabel("Amount (PKR)")
plt.ylabel("Number of Payments")
plt.tight_layout()
plt.savefig("output/chart3_amounts.png")
plt.close()

median = normal["amount_pkr"].median()
print(f"Insight 3: Most payments are small. The median payment is PKR {median:,.0f}.")