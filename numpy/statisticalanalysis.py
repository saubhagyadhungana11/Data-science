import numpy as np

salaries = np.array([15000, 18000, 22000, 25000, 30000,
                     35000, 40000, 45000, 50000])

# Calculate the 25th percentile.
# Calculate the 50th percentile.
# Calculate the 75th percentile.
# Find the median salary.

perc = np.percentile(salaries,25)
print(perc)
percc = np.percentile(salaries,50)
print(percc)
perrc = np.percentile(salaries,75)
print(perrc)
median = np.median(salaries)
print(median)













