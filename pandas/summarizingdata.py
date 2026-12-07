# groupby() splits a DataFrame into groups based on one or more column 
# values and lets you compute summary statistics per group.

import pandas as pd

sales = pd.DataFrame({
    "region": ["North", "North", "South", "South", "East", "East"],
    "category": ["Books", "Tech", "Books", "Tech", "Books", "Tech"],
    "amount": [120.0, 450.0, 80.0, 300.0, 150.0, 200.0],
    "units": [4, 2, 3, 1, 5, 2],
})

# Mean of numeric columns per region
print(sales.groupby("region").mean(numeric_only=True))

# Group by multiple columns and sum a single column
print(sales.groupby(["region", "category"])["amount"].sum())

# agg()
# agg() (alias aggregate()) lets you apply multiple aggregation functions at 
# once, compute different aggregations per column, and name output columns 
# cleanly using named aggregation

# Multiple functions on one column
print(sales.groupby("region")["amount"].agg(["count", "sum", "mean", "max"]))

# Named aggregations across columns
summary = sales.groupby("region").agg(
    total_sales=("amount", "sum"),
    avg_order=("amount", "mean"),
    total_units=("units", "sum"),
)
print(summary)

# value_counts()
# value_counts() counts occurrences of unique values in a Series 
# (descending by default). Pass normalize=True to get proportions/percentages.

# Count of each category
print(sales["category"].value_counts())

# Proportions (relative frequencies)
print(sales["region"].value_counts(normalize=True))

# Include missing values if present
print(sales["category"].value_counts(dropna=False))

# pivot_table()
# pivot_table() reshapes grouped data into a matrix with row index keys, 
# column keys, and an aggregation function (aggfunc, defaulting to "mean").

# Total sales by region (rows) and category (columns)
pt = sales.pivot_table(
    values="amount",
    index="region",
    columns="category",
    aggfunc="sum",
    fill_value=0,
)
print(pt)

# Multiple aggregation functions and row/column totals
pt_margins = sales.pivot_table(
    values="amount",
    index="region",
    columns="category",
    aggfunc=["sum", "mean"],
    margins=True,
    fill_value=0,
)
print(pt_margins)



