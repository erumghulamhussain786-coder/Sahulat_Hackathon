import pandas as pd

df = pd.read_csv("data/payments_messy.csv")

# ---- AMOUNTS ----
# Try to turn amounts into numbers. Anything that can't become a number turns into NaN.
nums = pd.to_numeric(df["amount_pkr"], errors="coerce")

bad_amounts = df[nums.isna()]
print("Rows with non-numeric amount:", len(bad_amounts))
print(bad_amounts["amount_pkr"].value_counts().head(20))

print("\nAmount summary (numbers only):")
print(nums.describe())
print("Zero or negative amounts:", (nums <= 0).sum())

# ---- DATES ----
# Try to read dates in the one expected format. Anything different becomes NaT (missing).
dates = pd.to_datetime(df["paid_at"], errors="coerce", format="%Y-%m-%d %H:%M:%S")

bad_dates = df[dates.isna()]
print("\nRows with a different date format:", len(bad_dates))
print(bad_dates["paid_at"].head(20))

print("\nEarliest date:", dates.min())
print("Latest date:", dates.max())