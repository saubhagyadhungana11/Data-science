import numpy as np

sales = np.array([
    1200, 1500, 1800, 900, 2100,
    2500, 1700, 1900, 800, 2200,
    2600, 1400, 1600, 2300, 2000
])

# Calculate total revenue.
# Calculate average daily revenue.
# Identify days when revenue exceeded 2000.
# Find the three highest sales values.
# Count days when revenue was below average.
# Calculate revenue after a 15% increase.
# Calculate the percentage of days with revenue above 1500

total_revenue = sales.sum()
print(total_revenue)
avg = sales.sum()/ len(sales)
print(avg)
exceed_revenue = sales[sales>2000]
print(exceed_revenue)
h1 = np.sort(sales)[-3:][::-1]
print(h1)
b_avg = sales[sales<avg]
print(b_avg)
increase = sales+1.15
print(increase)
percent = sales[sales>1500] * 10/100
print(percent)
 
 






