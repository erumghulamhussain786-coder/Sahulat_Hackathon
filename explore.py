import pandas as pd

# 1. Load the file
df = pd.read_csv("data/payments_messy.csv")

# 2. Show the column names and their data types
print("COLUMN TYPES:")
print(df.dtypes)

# 3. For each column, show the 10 most common values
for col in df.columns:
    print("\n--- Column:", col, "---")
    print(df[col].value_counts().head(10))