# Generate 100 random numbers representing customer purchases between Rs. 100 
# and Rs. 5000.
# - Calculate average purchase.
# - Find maximum and minimum purchases.
# - Count purchases above Rs. 3000.

import numpy as np 

arr = np.random.uniform(100, 5000, 100)

average_purchase = np.mean(arr)
max_purchase = np.max(arr)
min_purchase = np.min(arr)
count_above_3000 = np.sum(arr > 3000)











