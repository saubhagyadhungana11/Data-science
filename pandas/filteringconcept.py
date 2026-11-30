import pandas as pd

employees = pd.DataFrame(
    {
        "emp_name": ["Nisha", "Bikash", "Aakriti", "Pratik", "Sunita"],
        "department": ["Engineering", "Sales", "Engineering", "HR", "Sales"],
        "years_exp": [3, 7, 2, 5, 10],
        "salary_k": [75, 82, 68, 70, 95],
    },
    index=["E101", "E102", "E103", "E104", "E105"],
)

# Conditional filtering 
# Rows where salary_k is greater than 75
high_earners = employees[employees["salary_k"] > 75]

# Rows where department is Engineering
eng_staff = employees[employees["department"] == "Engineering"]

#Multiple conditions
# AND: Engineering AND at least 3 years of experience
senior_eng = employees[
    (employees["department"] == "Engineering") & (employees["years_exp"] >= 3)
]

# OR: salary_k under 70 OR salary_k at least 90
edge_salaries = employees[(employees["salary_k"] < 70) | (employees["salary_k"] >= 90)]

# Negation (~): exclude HR
non_hr = employees[~(employees["department"] == "HR")]

#.isin()
# Keep rows where department is Engineering or HR
tech_or_hr = employees[employees["department"].isin(["Engineering", "HR"])]

# Exclude specific employee IDs using ~
subset_ids = employees[~(employees.index.isin(["E101", "E104"]))]

#between()
# years_exp between 3 and 7 inclusive (3, 5, 7 match)
mid_exp = employees[employees["years_exp"].between(3, 7)]

# Exclude the endpoints using inclusive="neither" (only 5 matches)
strict_mid_exp = employees[employees["years_exp"].between(3, 7, inclusive="neither")]

#query()
# Equivalent to (department == "Sales") & (salary_k >= 80)
sales_high = employees.query('department == "Sales" and salary_k >= 80')

# Using "in" and local variables prefixed with @
target_depts = ["Engineering", "HR"]
min_salary = 70
matched = employees.query("department in @target_depts and salary_k >= @min_salary")
  
print("High Earners:\n", high_earners, "\n")
print("Engineering Staff:\n", eng_staff, "\n")
print("Senior Engineering Staff:\n", senior_eng, "\n")
print("Edge Salaries:\n", edge_salaries, "\n")
print("Non-HR Employees:\n", non_hr, "\n")
print("Tech or HR Employees:\n", tech_or_hr, "\n")
print("Subset of Employees (excluding E101 and E104):\n", subset_ids, "\n")
print("Employees with Mid-level Experience (3-7 years):\n", mid_exp, "\n")
print("Employees with Strict Mid-level Experience (3-7 years, exclusive):\n", strict_mid_exp, "\n")
print("Sales Employees with High Salary:\n", sales_high, "\n")
print("Matched Employees:\n", matched, "\n")
