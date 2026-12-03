import pandas as pd

df = pd.DataFrame({
    "name": ["Asha", "Bikram", None, "Asha"],
    "age": [25, None, 30, 25],
    "score": [88.5, 92.0, None, 88.5],
})

print("--- Missing value counts ---")
print(df.isnull().sum())

print("\n--- Dropped rows with any missing ---")
print(df.dropna())

df_filled = df.fillna({"name": "Unknown", "age": df["age"].median(), "score": 0})
print("\n--- Filled missing values ---")
print(df_filled)

print("\n--- Deduplicated rows ---")
print(df.drop_duplicates())

df_renamed = df.rename(columns={"name": "student_name", "score": "exam_score"})
print("\n--- Renamed columns ---")
print(df_renamed.columns.tolist())

df_types = pd.DataFrame({
    "age_str": ["25", "30", "40"],
    "price_str": ["10.5", "bad_val", "20.0"],
    "date_str": ["2026-01-15", "2026-02-20", "2026-03-10"],
    "status": ["active", "inactive", "active"],
})

df_types["age_str"] = df_types["age_str"].astype("int64")
df_types["price_str"] = pd.to_numeric(df_types["price_str"], errors="coerce")
df_types["date_str"] = pd.to_datetime(df_types["date_str"])
df_types["status"] = df_types["status"].astype("category")

print("--- Data types ---")
print(df_types.dtypes)

print("\n--- DataFrame info ---")
print(df_types.info())

print("\n--- Summary of all columns ---")
print(df_types.describe(include="all"))

print("\n--- Numeric and categorical summary ---")
print(df_types.describe(include=["number", "category"]))

df_types = pd.DataFrame({
    "age_str": ["25", "30", "40"],
    "price_str": ["10.5", "bad_val", "20.0"],
    "date_str": ["2026-01-15", "2026-02-20", "2026-03-10"],
    "status": ["active", "inactive", "active"],
})

df_types["age_str"] = df_types["age_str"].astype("int64")
df_types["price_str"] = pd.to_numeric(df_types["price_str"], errors="coerce")
df_types["date_str"] = pd.to_datetime(df_types["date_str"])
df_types["status"] = df_types["status"].astype("category")

print("--- Data types ---")
print(df_types.dtypes)

print("\n--- DataFrame info ---")
print(df_types.info())

print("\n--- Summary of all columns ---")
print(df_types.describe(include="all"))

print("\n--- Numeric and categorical summary ---")
print(df_types.describe(include=["number", "category"]))




