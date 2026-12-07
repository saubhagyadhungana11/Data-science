# Mean of numeric columns per region
# print(sales.groupby("region").mean(numeric_only=True))

# # Group by multiple columns and sum a single column
# print(sales.groupby(["region", "category"])["amount"].sum())