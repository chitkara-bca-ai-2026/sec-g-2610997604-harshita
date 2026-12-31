import numpy as np

print("SCIENTIFIC DATA PROCESSING TOOL")

n = int(input("\nHow many readings do you want to enter? "))
values = []

for i in range(n):
    val = float(input(f"Enter reading {i + 1}: "))
    values.append(val)

readings = np.array(values)
baseline = np.zeros(n)

print("\nArray Details")
print("Original Readings :", readings)
print("Dimensions (ndim) :", readings.ndim)
print("Shape             :", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype) :", readings.dtype)
print("Baseline (Zeros)  :", baseline)

print("\nAdjust Readings")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

added = readings + offset
scaled = readings * factor

print("\nAdjusted Arrays")
print(f"After adding {offset}       :", added)
print(f"After multiplying by {factor}:", scaled)