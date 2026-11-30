import pandas as pd

with open("messy_students.csv", "w", encoding="utf-8") as f:
    f.write("Name,Age,Score\n")
    f.write("Aarav,20,85\n")
    f.write("Sita,21,N/A\n")
    f.write("Bikash,19,78\n")
    f.write("Nisha,22,88\n")
    f.write("Average,-,84.5\n")

title_and_table = pd.DataFrame([
    ["Class 10 Results", None, None],
    ["Student", "Math", "Science"],
    ["Aarav", 80, 90],
    ["Sita", 95, 88],
    ["Bikash", 70, 75],
])

with pd.ExcelWriter("report_sheets.xlsx", engine="openpyxl") as writer:
    title_and_table.to_excel(writer, sheet_name="Marks", index=False, header=False)
    pd.DataFrame({"Subject": ["Math", "Science"], "PassMark": [40, 40]}).to_excel(
        writer, sheet_name="Rules", index=False
    )
    
        