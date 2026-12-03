import pandas as pd

sales_df = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, None, 1, 2],
    "phone": ["9841000001", None, "9841000003", None, None, "9841000001", "9841000002"],
    "rating": [4.5, 3.8, None, 5.0, None, 4.5, 4.2],
    "discount": [0.10, None, 0.05, 0.15, None, 0.10, 0.05],
    "region": ["Bagmati", None, "Gandaki", "Bagmati", None, "Bagmati", "Gandaki"],
    "invoice_id": ["INV-10", "INV-11", "INV-12", "INV-13", None, "INV-10", "INV-11"],
    "status": ["paid", "pending", "paid", "paid", None, "paid", "paid"],
    "Customer Name": ["Ramesh", "Sunita", "Kiran", "Maya", None, "Ramesh", "Sunita"],
    "Order Total ($)": ["120.00", "75.50", "invalid", "200.00", None, "120.00", "80.00"],
    "items_count": ["2", "1", "4", None, None, "2", "3"],
    "sale_date": ["2026-05-01", "2026-05-02", "2026-05-03", "2026-05-04", None, "2026-05-01", "2026-05-05"],
})
# isnull() and notnull(): Find all rows in sales_df where phone is missing 
# (isnull()), print how many rows match, and then filter to rows where both 
# rating and region are present (notnull()).

missing_phone = sales_df["phone"].isnull()
print(missing_phone)
match_rows = sales_df.duplicated(subset="phone",keep=False)
print(match_rows)

# dropna(): From sales_df, drop columns where all values are missing 
# (how="all", axis=1), and separately drop rows missing either customer_id or 
# invoice_id (subset=["customer_id", "invoice_id"]).

drop_columns = sales_df.dropna(how="all",axis=1)
print(drop_columns)
drop_rows = sales_df.dropna(subset=["customer_id","invoice_id"])
print(drop_rows)

# fillna(): Create a copy of sales_df where missing discount values are filled
# with 0.0 and missing region values are filled with "Unknown", without 
# modifying sales_df.

copy_sales = sales_df.fillna({
    "discount": 0.0,
    "region":"unknown"
})
print(copy_sales)

# Removing Duplicates: On sales_df, drop exact duplicate rows first, then 
# remove duplicate invoice_id entries while keeping the first occurrence 
# (keep="first").

remove_dupli = sales_df.drop_duplicates()
print(remove_dupli)
remove_more = sales_df.drop_duplicates("invoice_id",keep="first")
print(remove_more)

# Renaming Columns: Rename "Customer Name" to "customer_name" and "Order Total
# ($)" to "order_total_usd", then format all column names to lowercase with 
# spaces replaced by underscores and leading/trailing spaces stripped.

# Changing Data Types: On a copy of sales_df, convert items_count to nullable 
# "Int64", coerce "Order Total ($)" (after renaming to "order_total_usd") to 
# numeric with errors="coerce", parse sale_date with pd.to_datetime(), and 
# cast status to "category".

changing_types = sales_df.copy()

changing_types = changing_types.rename(columns={
    "Customer Name": "customer_name",
    "Order Total ($)": "order_total_usd"
})

changing_types.columns = changing_types.columns.str.lower().str.replace(" ", "_")

changing_types["items_count"] = changing_types["items_count"].astype("Int64")
changing_types["order_total_usd"] = pd.to_numeric(
    changing_types["order_total_usd"], errors="coerce"
)
changing_types["sale_date"] = pd.to_datetime(changing_types["sale_date"])
changing_types["status"] = changing_types["status"].astype("category")

print(changing_types.dtypes)   























































