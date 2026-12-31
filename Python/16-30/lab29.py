import os
import pandas as pd

print("SALES DATA ANALYSIS")

filename = "sales_data.csv"
if not os.path.exists(filename):
    sample = pd.DataFrame({
        "Txn_ID": ["T101", "T102", "T103", "T104", "T105", "T106", "T107", "T108"],
        "Customer": ["Aman", "Riya", "Karan", "Neha", "Vikram", "Simran", "Kabir", "Ananya"],
        "City": ["Delhi", "Pune", "Delhi", "Chandigarh", "Pune", "Delhi", "Chandigarh", "Pune"],
        "Category": ["Electronics", "Stationery", "Furniture", "Electronics", "Electronics", "Stationery", "Furniture", "Stationery"],
        "Amount": [3200, 450, 4500, 1800, 2600, 750, 3900, 1200],
    })
    sample.to_csv(filename, index=False)

df = pd.read_csv(filename)

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))
print("\nDataset Shape:", df.shape)
print("\nFirst 5 Rows :")
print(df.head(5).to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
filtered_amt = df[df["Amount"] >= min_amt]
print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
print(filtered_amt.to_string(index=False))
print("Total Matching Records:", len(filtered_amt))

city = input("\nEnter City name to filter: ")
filtered_both = df[(df["City"] == city) & (df["Amount"] >= min_amt)]
print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
print(filtered_both.to_string(index=False))
print("Total Matching Records:", len(filtered_both))