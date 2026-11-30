import pandas as pd

orders = pd.DataFrame(
    {
        "customer": ["Aarav", "Maya", "Rohan", "Sita", "Bikash", "Nisha"],
        "category": ["Electronics", "Books", "Electronics", "Home", "Books", "Home"],
        "city": ["Kathmandu", "Pokhara", "Lalitpur", "Bhaktapur", "Kathmandu", "Pokhara"],
        "amount": [120.0, 25.0, 340.0, 85.0, 45.0, 150.0],
        "quantity": [1, 2, 1, 3, 1, 2],
    },
    index=["O-101", "O-102", "O-103", "O-104", "O-105", "O-106"],
)

# Conditional filtering: Select all rows where amount is strictly greater than 100.

select_rows = orders[orders["amount"]>100]
print(select_rows)

# Multiple conditions (&, |):
# Select rows where category is "Electronics" and quantity is greater than or 
# equal to 1, while amount is less than 200.
# Select rows where city is "Kathmandu" or amount is greater than or equal to 
# 150.

select_category = orders[(orders["category"]=="Electronics") & (orders["quantity"]>=1)&(orders["amount"]<200)]
print(select_category)
select_city = orders[(orders["city"]=="Kathmandu") | (orders["amount"]>=150)]
print(select_city)

# isin(): Select rows whose city is in ["Pokhara", "Bhaktapur"], and separately 
# select rows whose category is NOT in ["Books", "Home"].

selecty_rows = orders[(orders["city"].isin(["Pokhara","Bhaktapur"]))]
print(selecty_rows)
selecty_category = orders[~(orders["category"].isin(["Books","Home"]))]
print(selecty_category)

# between(): Select rows where amount falls between 45 and 150 (inclusive on 
# both ends), and then write a second version that excludes both endpoints.

select_falls = orders[(orders["amount"].between(45,150))]
print(select_falls)
select_version = orders[orders["amount"].between(45,150,inclusive="neither")]
print(select_version)

# query(): Use .query() to select rows where category is "Books" or "Home" and 
# quantity is at least 2, and write another .query() filter using a local 
# Python variable prefixed with @ for a minimum amount threshold.

selecting_query = orders.query('(category== "Books" or category=="Home") and quantity >=2')
print(selecting_query)
targeting = ["Electronics","Books"]
nums = 220
select_query = orders.query('category in @targeting and amount>=@nums')
print(select_query)



