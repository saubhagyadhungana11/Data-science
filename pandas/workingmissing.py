import pandas as pd

df = pd.DataFrame({
    "user_id": [101, 102, 103, 104, None, 101],
    "email": ["asha@example.com", None, "sita@example.com", "hari@example.com", None, "asha@example.com"],
    "points": [120, 85, None, 150, None, 120],
    "salary": [50000.0, 62000.0, 58000.0, None, None, 50000.0],
    "department": ["Sales", "Engineering", None, "HR", None, "Sales"],
    "order_id": ["O-1", "O-2", "O-3", "O-4", None, "O-1"],
    "updated_at": [
        "2026-01-10 09:00",
        "2026-01-11 10:30",
        "2026-01-12 14:15",
        "2026-01-13 08:20",
        None,
        "2026-01-14 16:45",
    ],
    "First Name": ["Asha", "Bikram", "Sita", "Hari", None, "Asha"],
    "Total ($)": ["37.50", "N/A", "24.00", "45.00", None, "37.50"],
    "quantity": ["3", "2", "1", "3", None, "3"],
    "unit_price": ["12.50", "N/A", "24.00", "15.00", None, "12.50"],
    "order_date": ["2026-01-10", "2026-01-11", "2026-01-12", "2026-01-13", None, "2026-01-14"],
})

# Missing Values (isnull() and notnull()): Filter df to keep only rows where 
# email is present (notnull()), then print the count of missing values 
# (isnull().sum()) per column on that filtered result.

filtering = df[df['email'].notnull()]
print(filtering.isnull().sum())

# Missing Values (dropna()): Starting from df, create a DataFrame dropping 
# rows where all values are missing (how="all"), and another dropping rows 
# where user_id is missing (subset=["user_id"]).

print(df.dropna(how="all"))
print(df.dropna(subset=["user_id"]))

# Missing Values (fillna()): Create a copy of df where missing salary values 
# are filled with the median of salary and missing department values are 
# filled with "General", leaving the original df unchanged.

copy_work=df.copy()
print(copy_work["salary"].fillna(copy_work["salary"].median()))
print(copy_work["department"].fillna("general"))

# Removing Duplicates: From df, remove exact duplicate rows first 
# (drop_duplicates()), then remove duplicate order_id entries while keeping 
# the last row for each order_id.

remove = df.drop_duplicates()
remove_id = df.drop_duplicates("order_id",keep="last")
print(remove)
print(remove_id)

# Renaming Columns: Rename "First Name" to "first_name" and "Total ($)" to 
# "total_usd", and standardize all column names to lowercase with spaces 
# replaced by underscores.

renaming = df.rename(columns={"First Name":"first_name","Total ($)":"total_usd"})
print(renaming)
df.columns = df.columns.str.lower().str.replace(" ","_")
print(df.columns)

# Changing Data Types: On df, convert quantity to a nullable integer 
# ("Int64" so None stays missing), convert unit_price to numeric using 
# errors="coerce", and parse order_date with pd.to_datetime().

quality = df["quantity"].astype("Int64")
price = pd.to_numeric(df["unit_price"],errors="coerce")
parsing = pd.to_datetime(df["order_date"])
print(quality)
print(price)
print(parsing)
    






