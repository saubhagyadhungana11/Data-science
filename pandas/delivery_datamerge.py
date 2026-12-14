import pandas as pd

# 1. Two shift batches (same columns, for concat)
shipments_am = pd.DataFrame({
    "ship_id": [501, 502, 503],
    "rider_id": [11, 12, 13],
    "hub_id": ["H1", "H2", "H1"],
})

shipments_pm = pd.DataFrame({
    "ship_id": [504, 505],
    "rider_id": [12, 14],
    "hub_id": ["H3", "H2"],
})

# concat(): Stack shipments_am and shipments_pm vertically into all_shipments 
# with ignore_index=True.

vert_stack = pd.concat([shipments_am,shipments_pm],ignore_index=True)
print(vert_stack)

# 2. Rider and hub tables (for merge)
riders = pd.DataFrame({
    "rider_id": [11, 12, 13, 15],
    "rider_name": ["Dipak", "Sarita", "Manoj", "Rekha"],
    "vehicle": ["Bike", "Scooter", "Bike", "Van"],
})

hubs = pd.DataFrame({
    "hub_id": ["H1", "H2", "H3", "H4"],
    "zone": ["North", "Central", "South", "East"],
})

# merge(): Left-merge all_shipments with riders on rider_id, then left-merge 
# that result with hubs on hub_id.

shipments_add = vert_stack.groupby(["rider_id","hub_id"],as_index=False).sum()
print(shipments_add)
merge_shipments = pd.merge(shipments_add,riders,on="rider_id",how="left")
hub_results = pd.merge(shipments_add,hubs,on="hub_id",how="left")
print(hub_results)

# 3. Indexed tables (for join)
rider_ratings = pd.DataFrame(
    {"avg_rating": [4.8, 4.6, 4.9]},
    index=[11, 12, 13],
)

rider_bonuses = pd.DataFrame(
    {"bonus_npr": [300, 500, 250]},
    index=[11, 13, 14],
)

# join(): Join rider_ratings with rider_bonuses on their index using 
# how="left", and also run how="inner" to keep only riders present in 
# both tables.

rate_rider = rider_ratings.join(rider_bonuses,how="left")
print(rate_rider)
present_riders = rider_ratings.join(rider_bonuses,how="inner")
print(present_riders)






