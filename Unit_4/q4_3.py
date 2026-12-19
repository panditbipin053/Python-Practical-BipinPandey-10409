# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 4, Q4.3

import numpy as np

rng = np.random.default_rng(42)
data = rng.uniform(100, 1000, 120).round(2)
data[[5, 50]] = -1  # deliberately invalid values

month = data.reshape(30, 4)   # view of data: days x stores
weekly = data[:120].reshape(3, 10, 4)

# replace invalid values with the median of valid values
masked = np.ma.masked_less(month, 0)
month[:] = masked.filled(np.ma.median(masked))

for axis, name in ((0, "Store (column)"), (1, "Day (row)")):
    print(f"\n{name}-wise statistics")
    print("Sum:", month.sum(axis=axis).round(2))
    print("Mean:", month.mean(axis=axis).round(2))
    print("Std:", month.std(axis=axis).round(2))
    print("Argmax:", month.argmax(axis=axis))

print("\nWeekly view shape:", weekly.shape)
print("First 7 days:\n", month[0:7])
print("Store 2, all days:\n", month[:, 1])

limit = np.percentile(month, 90)
print("\nOutliers above 90th percentile:", month[month > limit])

share = month / month.sum(axis=1, keepdims=True) * 100  # broadcasting
print("Percentage share (first 5 days):\n", share[:5].round(2))
tax = np.array([1.05, 1.12, 1.18, 1.05])
print("With tax (first 5 days):\n", (month * tax)[:5].round(2))
