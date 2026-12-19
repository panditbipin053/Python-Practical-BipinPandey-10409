# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 5, Q5.1

import numpy as np
import pandas as pd

n = 15
df = pd.DataFrame({
    "Order_ID": range(101, 101 + n),
    "Date": pd.date_range("2026-01-01", periods=n),
    "Region": ["North", "South", "East", "West", "North"] * 3,
    "Category": ["Electronics", "Grocery", "Clothing"] * 5,
    "Product": ["Phone", "Rice", "Shirt"] * 5,
    "Units_Sold": [2, 10, 3, np.nan, 8, 5, 1, 12, np.nan, 4, 6, 9, 2, 7, 3],
    "Unit_Price": [15000, 60, 500, 14000, 55, np.nan, 16000, 65, 450, 15500, 60, 520, np.nan, 58, 480],
})
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # 2 duplicates
print("Before cleaning:", df.shape)

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
# price median per category, so rice does not get a phone's price
df["Unit_Price"] = df["Unit_Price"].fillna(
    df.groupby("Category")["Unit_Price"].transform("median"))
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("After cleaning:", df.shape)

print("\nloc (North):\n", df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])
print("\niloc (first 5 rows):\n", df.iloc[:5, :5])
for col in ("Region", "Category"):
    print(f"\nBy {col}:\n", df.groupby(col)["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n", df.describe())
