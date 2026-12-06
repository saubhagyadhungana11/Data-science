import pandas as pd

courses_db = pd.DataFrame({
    "course_id": [401, 402, 403, 404, 405],
    "course_name": ["Intro to ML", "Web Dev", "Data Viz", "Linux Basics", "Git Essentials"],
    "fee": [120.0, 95.0, 110.0, 80.0, 60.0],
    "enrolled": [45, 70, 30, 55, 90],
    "level_code": ["BEG", "INT", "INT", "BEG", "BEG"],
    "audit_flag": ["y", "y", "y", "y", "y"],
})

# Create a new DataFrame courses_clean by dropping the audit_flag column.

courses_clean = courses_db.drop(columns="audit_flag")
print(courses_clean)

# Add a total_tuition column equal to fee * enrolled.

courses_clean["total_tuition"] = courses_clean["fee"] * courses_clean["enrolled"]
print(courses_clean["total_tuition"])

# Update fee by reducing it by 10.0 for courses where enrolled >= 70.

courses_clean.loc[courses_clean["enrolled"]>=70,"fee"] -= 10.0
print(courses_clean)

# Map level_code using {"BEG": "Beginner", "INT": "Intermediate", 
# "ADV": "Advanced"} into a new level_name column.

manipulate = {"BEG": "Beginner", "INT": "Intermediate", 
"ADV": "Advanced"}
courses_clean["level_name"] = courses_clean["level_code"].map(manipulate)
print(courses_clean)

# Use .apply() across rows (axis=1) to create a catalog_card column formatted 
# as "<course_name> (<level_name>) - $<total_tuition>".
mapit = {"BEG": "Beginner", "INT": "Intermediate", 
"ADV": "Advanced"}
courses_clean["catalog_card"] = courses_clean.apply(
    lambda row: f"{row["course_name"]} [{mapit[row["level_code"]]}]-${row["fee"]} * {row["enrolled"]}",
    axis=1
)
print(courses_clean)    

# Sort courses_clean by total_tuition descending (ascending=False) and reset 
# the index (reset_index(drop=True)). 

courses_clean["total_tuition"] = courses_clean["fee"] * courses_clean["enrolled"]
sorting = courses_clean.sort_values(
    by=["total_tuition"],
    ascending=[False]
).reset_index(drop=True)
print(sorting)









