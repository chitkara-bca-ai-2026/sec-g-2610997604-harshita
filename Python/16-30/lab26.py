import numpy as np

print("IMAGE DATA PROCESSING TOOL")

grid = np.arange(10, 170, 10).reshape(4, 4)
print("\n--- 1. Original 4x4 Pixel Grid ---")
print(grid)
print("Shape      :", grid.shape)
print("Dimensions :", grid.ndim)

print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0]   :", grid[0, 0])
print("Bottom-right   [-1, -1] :", grid[-1, -1])

r = int(input("Enter row index (0-3) to inspect    : "))
c = int(input("Enter column index (0-3) to inspect : "))
if 0 <= r <= 3 and 0 <= c <= 3:
    print(f"Pixel at ({r}, {c}) = {grid[r, c]}")
else:
    print("Invalid index.")

print("\n--- 3. Slicing & Cropping ---")
col = int(input("Enter column index (0-3) to extract full column: "))
if 0 <= col <= 3:
    print(f"Column {col} pixels:", grid[:, col])

crop = grid[:2, :2].copy()
bright = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
crop = crop + bright
print("Brightened Crop:")
print(crop)
print(f"Original Image Top-Left [0, 0] Still Unchanged: {grid[0, 0]}")

print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):")
print(grid.reshape(2, 8))
print("Transposed (.T):")
print(grid.T)
flat = grid.flatten()
print("Flattened Back to 1D:", flat)
print("Flattened Shape     :", flat.shape)