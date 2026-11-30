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

# Single column: Select "department" as a Series, and then select "salary_k" 
# as a DataFrame.

e1 = employees["department"]
print(e1)
e2 = employees[["salary_k"]]
print(e2)

# Multiple columns: Create a new DataFrame containing only "emp_name", 
# "salary_k", and "department" in that exact order.
print(employees[["emp_name","salary_k","department"]])

# Row slicing and filtering:
# Select the second and third rows by integer position.
# Select rows from "E102" through "E104" by label.
# Filter for rows where "years_exp" is greater than or equal to 5 and 
# "department" is "Sales".

select = employees[1:3]
print(select)
selects = employees.loc["E102":"E104"]
print(selects)
filtering = employees.loc[employees["years_exp"]>=5,["department"]]
print(filtering)

# Label-based selection (.loc[]): Select "emp_name" and "years_exp" for 
# employees "E101", "E103", and "E105", and also get "salary_k" for rows where 
# "salary_k" is less than 80.

label_based = employees.loc[["E101","E103","E105"],["emp_name","years_exp"]]
print(label_based)
label_basis = employees.loc[employees["salary_k"]<80]
print(label_basis)

# Position-based selection (.iloc[]): Select the last two rows and the first 
# two columns using integer positions, and retrieve the single scalar value 
# for "emp_name" in the fourth row.

position_based = employees.iloc[3:5,0:2]
print(position_based)
single_value = employees.iloc[3,0]
print(single_value)

