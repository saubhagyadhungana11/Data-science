import pandas as pd

# ─── 1. Working with dates ───────────────────────────────────────────

orders = pd.DataFrame({
    "order_id":   [1, 2, 3],
    "order_date": ["2026-01-15", "2026-02-20", "2026-03-05"],
    "ship_date":  ["2026-01-18", "2026-02-22", "2026-03-10"],
})

# Parse strings into datetime64
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders["ship_date"]  = pd.to_datetime(orders["ship_date"])

# Extract calendar components with .dt
orders["year"]       = orders["order_date"].dt.year
orders["month"]      = orders["order_date"].dt.month
orders["day_name"]   = orders["order_date"].dt.day_name()

# Compute delivery time in days
orders["delivery_days"] = (orders["ship_date"] - orders["order_date"]).dt.days

print(orders)   

# Filter orders on or after a specific date
after_feb = orders[orders["order_date"] >= "2026-02-01"]
print(after_feb)   

# ─── 2. String operations ────────────────────────────────────────────

customers = pd.DataFrame({
    "full_name": ["  Asha Sharma ", "BIKRAM THAPA", "sita-gurung"],
    "email":     ["asha@example.com", "bikram@work.org", "sita@example.com"],
})

# Clean whitespace and normalize casing
customers["clean_name"] = (
    customers["full_name"]
    .str.strip()
    .str.replace("-", " ", regex=False)
    .str.title()
)

# Extract email domain and check substring match
customers["domain"]     = customers["email"].str.split("@").str[1]
customers["is_example"] = customers["email"].str.contains("example.com", regex=False)

print(customers)   

# ─── 3. set_index() and reset_index() ────────────────────────────────

df = pd.DataFrame({
    "sku":   ["A10", "B20", "C30"],
    "stock": [50, 12, 85],
    "price": [19.99, 45.00, 9.50],
})

# Promote 'sku' to row index
indexed_df = df.set_index("sku")
print(indexed_df)   

# Access a single row by its index label
print(indexed_df.loc["B20"])   

# Return 'sku' back to a normal column
restored_df = indexed_df.reset_index()
print(restored_df)   

# Reset index and DISCARD the old index (don't keep it as a column)
dropped_idx_df = indexed_df.reset_index(drop=True)
print(dropped_idx_df)   

# ─── 4. Exporting CSV and Excel Files ────────────────────────────────

restored_df.to_csv("cleaned_inventory.csv", index=False)
restored_df.to_excel("cleaned_inventory.xlsx", sheet_name="Inventory", index=False)
print("Files written: cleaned_inventory.csv, cleaned_inventory.xlsx")   

