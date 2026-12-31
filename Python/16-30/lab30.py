import os
import pandas as pd

print("STATISTICAL DATA ANALYSIS")

filename = "campus_sales.csv"
if not os.path.exists(filename):
    sample = pd.DataFrame({
        "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar", "Apr", "Apr"],
        "City": ["Delhi", "Pune", "Delhi", "Pune", "Delhi", "Pune", "Delhi", "Pune"],
        "Units_Sold": [120, 90, 145, 105, 170, 115, 185, 130],
        "Revenue": [40000, 30000, 48000, 34000, 56000, 38000, 61000, 43000],
    })
    sample.to_csv(filename, index=False)

df = pd.read_csv(filename)

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
for col in ["Units_Sold", "Revenue"]:
    print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")

col = input("\nSelect column (Units_Sold / Revenue): ")
print(f"\n--- Summary for '{col}' ---")
print(f"Mean Value    : {df[col].mean():.2f}")
print(f"Maximum Value : {df[col].max()}")
print(f"Minimum Value : {df[col].min()}")

max_row = df.loc[df[col].idxmax()]
min_row = df.loc[df[col].idxmin()]

print("\n--- Record with Highest Value ---")
print(max_row.to_string())

print("\n--- Record with Lowest Value ---")
print(min_row.to_string())