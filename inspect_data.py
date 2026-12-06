
import pandas as pd
import os

# Get all files from data folder
files = os.listdir("data")

# Read each CSV file
for file in files:

    if file.endswith(".csv"):

        print("\nFile Name:", file)

        df = pd.read_csv("data/" + file)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nDataset Shape:")
        print(df.shape)

        print("\nDataset Information:")
        df.info()

        print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
df = pd.read_csv("data/" + file)
print("File:", file)
print("Shape:", df.shape)
print("Total missing values:", df.isnull().sum().sum())