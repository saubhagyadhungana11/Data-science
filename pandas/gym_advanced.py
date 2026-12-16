import pandas as pd

gym_memberships = pd.DataFrame({
    "member_code": ["  gm-201 ", " GM-202", "gm-203  ", "  Gm-204", "GM-205 "],
    "member_name": ["  prabin_lama ", "SUNITA RAI", "dipesh-kc", "  anusha bhandari ", "ROSHAN_THAPA"],
    "member_email": [
        "prabin@fitness.io",
        "sunita@example.com",
        "dipesh@health.org",
        "anusha@example.com",
        "roshan@club.net",
    ],
    "start_date": ["2026-01-10", "2026-02-01", "2026-02-15", "2026-03-01", "2026-03-20"],
    "end_date": ["2026-04-10", "2026-03-03", "2026-08-15", "2026-03-31", "2026-06-18"],
    "monthly_fee_npr": [2500.0, 3000.0, 2200.0, 2800.0, 3500.0],
})

# Working with Dates: Convert start_date and end_date to datetime objects, 
# compute active_days ((end_date - start_date).dt.days), extract start_quarter
# using .dt.quarter, and filter memberships lasting more than 45 days.

gym_memberships["start_date"] = pd.to_datetime(gym_memberships["start_date"])
gym_memberships["end_date"] = pd.to_datetime(gym_memberships["end_date"])
print(gym_memberships)

gym_memberships["active_days"] = (gym_memberships["end_date"]-gym_memberships["start_date"]).dt.days
gym_memberships["start_quarter"] = gym_memberships["start_date"].dt.quarter
print(gym_memberships)
print(gym_memberships["active_days"]>45)

# set_index() and reset_index(): Set member_code as the index in 
# indexed_members, inspect a record using .loc[...], and then reset the 
# index (reset_index()).

gym_memberships["member_code"] = gym_memberships["member_code"].str.strip()
indexed_members = gym_memberships.set_index("member_code")
print(indexed_members)gt
print(indexed_members.loc["gm-201"])
print(indexed_members.reset_index(drop=True))

# Exporting CSV and Excel Files: Add an estimated_total_npr column equal to 
# monthly_fee_npr * (active_days / 30), then export the cleaned DataFrame to 
# clean_memberships.csv and clean_memberships.xlsx with index=False.

gym_memberships["estimated_total_npr"] = (gym_memberships["monthly_fee_npr"] * gym_memberships["active_days"]/30)
print(gym_memberships)
gym_memberships.to_csv("clean_memberships.csv")
gym_memberships.to_excel("clean_memberships.xlsx")


