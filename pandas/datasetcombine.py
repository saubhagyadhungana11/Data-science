import pandas as pd

q1 = pd.DataFrame({
    "order_id": [1, 2],
    "amount": [100.0, 250.0],
})

q2 = pd.DataFrame({
    "order_id": [3, 4],
    "amount": [175.0, 300.0],
})

# Stack vertically (default axis=0)
all_orders = pd.concat([q1, q2], ignore_index=True)
print("=== concat vertical ===")
print(all_orders)

# Stack side by side horizontally (axis=1)
extras = pd.DataFrame({"shipped": [True, True, False, True]})
wide_orders = pd.concat([all_orders, extras], axis=1)
print("\n=== concat horizontal ===")
print(wide_orders)

# merge()
customers = pd.DataFrame({
    "cust_id": [10, 20, 30],
    "name": ["Asha", "Bikram", "Sita"],
})

purchases = pd.DataFrame({
    "order_id": [501, 502, 503, 504],
    "cust_id": [10, 10, 30, 99],
    "total": [40.0, 85.0, 120.0, 55.0],
})

# Inner join
inner_df = pd.merge(customers, purchases, on="cust_id", how="inner")
print("\n=== merge inner ===")
print(inner_df)

# Left join
left_df = pd.merge(customers, purchases, on="cust_id", how="left")
print("\n=== merge left ===")
print(left_df)

# Outer join
outer_df = pd.merge(customers, purchases, on="cust_id", how="outer")
print("\n=== merge outer ===")
print(outer_df)

# join()
profiles = pd.DataFrame(
    {"city": ["Kathmandu", "Pokhara", "Sauraha"]},
    index=[10, 20, 30],
)

scores = pd.DataFrame(
    {"loyalty_pts": [500, 320]},
    index=[10, 40],
)

# Left join on index (default)
joined_left = profiles.join(scores)
print("\n=== join left (on index) ===")
print(joined_left)

# Inner join on index
joined_inner = profiles.join(scores, how="inner")
print("\n=== join inner (on index) ===")
print(joined_inner)   