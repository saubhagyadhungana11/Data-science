import pandas as pd

retail_tx = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "city": [
        "Kathmandu", "Pokhara", "Kathmandu", "Lalitpur", "Pokhara",
        "Kathmandu", "Lalitpur", "Pokhara", "Kathmandu", "Lalitpur",
    ],
    "channel": [
        "Online", "Store", "Store", "Online", "Online",
        "Online", "Store", "Store", "Store", "Online",
    ],
    "category": [
        "Electronics", "Groceries", "Groceries", "Electronics", "Apparel",
        "Apparel", "Electronics", "Groceries", "Electronics", "Apparel",
    ],
    "revenue": [450.0, 60.0, 85.0, 520.0, 140.0, 190.0, 380.0, 75.0, 610.0, 115.0],
    "items": [2, 5, 4, 1, 3, 2, 2, 6, 3, 2],
})

# groupby(): Compute the total revenue for each city, and separately compute 
# 'the average items per city and channel pair.

grouping_data = retail_tx.groupby("city").sum(numeric_only=True)
print(grouping_data)
group_avg = grouping_data.groupby("city").mean()
print(group_avg)

# agg(): Group by category and use named aggregation to calculate 
# total_revenue (sum of revenue), avg_revenue (mean of revenue), and 
# total_items (sum of items).

summing = retail_tx.groupby("category").agg(
    total_revenue = ("revenue","sum"),
    avg_revenue = ("revenue","mean"),
    total_items = ("items","sum")
)
print(summing)

# value_counts(): Find the frequency count of each channel, and get the 
# relative proportions (normalize=True) of each category

counting = retail_tx["channel"].value_counts(normalize=True )
print(counting)

# pivot_table(): Build a pivot table with city as rows, channel as columns, 
# revenue as values, and "sum" as aggfunc (filling missing cells with 0).

new_table = retail_tx.pivot_table(
    index = "city",
    columns= "channel",
    values="revenue",
    aggfunc="sum",
    fill_value= 0 
)
print(new_table)



