import pandas as pd

# 1. Simple CSV file (comma-separated, clean)
with open("simple_students.csv", "w", encoding="utf-8") as f:
    f.write("Name,Age,Score\n")
    f.write("Aarav,20,85\n")
    f.write("Sita,21,92\n")
    f.write("Bikash,19,78\n")
    f.write("Nisha,22,88\n")
    f.write("Rohan,20,95\n")

# 2. Simple Excel file (one sheet called 'Scores')
df_temp = pd.DataFrame({
    "Name": ["Aarav", "Sita", "Bikash", "Nisha", "Rohan"],
    "Age": [20, 21, 19, 22, 20],
    "Score": [85, 92, 78, 88, 95]
})
df_temp.to_excel("simple_scores.xlsx", sheet_name="Scores", index=False)

