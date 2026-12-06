import pandas as pd

students_db = pd.DataFrame({
    "student_id": [10, 20, 30, 40, 50],
    "name": ["Aarav", "Priya", "Rohan", "Nisha", "Kabir"],
    "score": [78, 92, 64, 85, 55],
    "grade_code": ["B", "A", "C", "B", "D"],
    "status": ["active", "active", "probation", "active", "probation"],
    "debug_tag": ["raw", "raw", "raw", "raw", "raw"],
})

# Adding new columns
students_db["passed"] = students_db["score"] >= 60
students_db = students_db.assign(bonus_score=students_db["score"] + 5)

# Updating values
students_db.loc[students_db["student_id"] == 30, "score"] = 70
students_db.loc[students_db["score"] >= 85, "status"] = "honors"

# Removing columns
db_clean = students_db.drop(columns=["debug_tag"])

# Sorting
db_sorted = db_clean.sort_values(
    by=["score", "student_id"],
    ascending=[False, True],
).reset_index(drop=True)

# apply()
db_sorted["summary"] = db_sorted.apply(
    lambda row: f"{row['name']} ({row['student_id']}): {row['score']} pts",
    axis=1,
)

# map()
grade_names = {
    "A": "Distinction",
    "B": "Merit",
    "C": "Pass",
    "D": "Needs Improvement",
}
db_sorted["standing"] = db_sorted["grade_code"].map(grade_names)

# --- Output ---
print("--- DataFrame ---")
print(db_sorted)

print("\n--- Dtypes ---")
print(db_sorted.dtypes)

# Only the 3 include options that actually differ:
for inc in ["number", "str", "bool"]:
    print(f"\n--- describe(include={inc!r}) ---")
    result = db_sorted.describe(include=inc)
    if result.empty:
        print("(no columns match)")
    else:
        print(result)   
