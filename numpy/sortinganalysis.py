import numpy as np


prices = np.array([450, 200, 800, 350, 600, 150])

# Sort prices in ascending order.
# Sort in descending order.
# Find the indices of the three most expensive products.

sorting = np.sort(prices)
sorting_de = np.sort(prices)[::-1]
indices = np.argsort(prices)[-3:][::-1]
print(sorting)
print(sorting_de)
print(indices)









