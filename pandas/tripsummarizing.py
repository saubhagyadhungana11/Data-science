import pandas as pd

trip_bookings = pd.DataFrame({
    "booking_id": [301, 302, 303, 304, 305, 306, 307, 308, 309, 310],
    "destination": [
        "Pokhara", "Sauraha", "Kathmandu", "Pokhara", "Sauraha",
        "Kathmandu", "Pokhara", "Sauraha", "Kathmandu", "Pokhara",
    ],
    "package_type": [
        "Adventure", "Wildlife", "Heritage", "Relaxation", "Wildlife",
        "Adventure", "Adventure", "Relaxation", "Heritage", "Wildlife",
    ],
    "guide": [
        "Bikash", "Suman", "Asha", "Bikash", "Suman",
        "Asha", "Bikash", "Suman", "Asha", "Bikash",
    ],
    "fare_usd": [320.0, 240.0, 180.0, 290.0, 275.0, 350.0, 310.0, 220.0, 195.0, 260.0],
    "guests": [2, 3, 2, 4, 2, 1, 3, 2, 2, 2],
})
# groupby(): Compute the total fare_usd by destination, and separately 
# calculate the average guests for each package_type and guide pair.

total_fare = trip_bookings.groupby(["fare_usd","destination"]).sum(numeric_only = True)
avg_fare = trip_bookings.groupby(["package_type","guide"]).mean(numeric_only=True)
print(total_fare)
print(avg_fare)

# agg(): Group by package_type and use named aggregation to calculate 
# total_fare (sum of fare_usd), avg_fare (mean of fare_usd), and 
# total_guests (sum of guests).

group_fare = trip_bookings.groupby("package_type").agg(
    total_fare = ("fare_usd","sum"),
    avg_fare = ("fare_usd","sum"),
    total_guests = ("guests","sum")
)
print(group_fare)

# value_counts(): Count how many bookings each guide handled, and find the 
# relative proportions (normalize=True) of each destination.

booking_count = trip_bookings["guide"].value_counts()
print(booking_count)
booking_proportions = trip_bookings["destination"].value_counts(normalize=True)
print(booking_proportions)

# pivot_table(): Build a pivot table with destination as rows, package_type 
# as columns, fare_usd as values, and "sum" as aggfunc 
# (filling missing entries with 0).

table_destination = trip_bookings.pivot_table(
    index="destination",
    columns="package_type",
    values="fare_usd",
    aggfunc="sum",
    fill_value=0
)
print(table_destination)


















