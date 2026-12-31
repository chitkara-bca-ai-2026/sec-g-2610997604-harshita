import numpy as np

print("DATA ANALYSIS & VARIATION TOOL")

n = int(input("\nHow many values do you want to analyze? "))
vals = []
for i in range(n):
    vals.append(float(input(f"Enter value {i + 1}: ")))

data = np.array(vals)
mean = np.mean(data)
std = np.std(data)
var = np.var(data)

print("\n--- Dataset Summary ---")
print("Values Entered :", data)
print("Total Count    :", data.size)
print(f"Sum            : {np.sum(data):.2f}")
print(f"Mean (Average) : {mean:.2f}")
print(f"Minimum        : {np.min(data):.2f}")
print(f"Maximum        : {np.max(data):.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var) : {var:.2f}")
print(f"Std Deviation  : {std:.2f}")
if std < 10:
    print("Spread Insight : Low variation (values stay close to the mean).")
else:
    print("Spread Insight : High variation (values are widely spread out).")

above_mean = data[data > mean]
print("\n--- Values Above Mean ---")
print("Above-Mean Values :", above_mean)
print("Count Above Mean  :", above_mean.size)