import pandas as pd

fitness_logs = pd.DataFrame({
    "session_id": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
    "member_tier": [
        "Gold", "Silver", "Gold", "Bronze", "Silver",
        "Gold", "Bronze", "Silver", "Gold", "Bronze",
    ],
    "workout_type": [
        "Cardio", "Strength", "Yoga", "Cardio", "Cardio",
        "Strength", "Yoga", "Yoga", "Cardio", "Strength",
    ],
    "coach": [
        "Rohan", "Maya", "Maya", "Rohan", "Kabir",
        "Kabir", "Maya", "Maya", "Rohan", "Kabir",
    ],
    "calories_burned": [420, 310, 210, 390, 450, 360, 195, 230, 480, 290],
    "duration_min": [45, 50, 60, 40, 50, 55, 45, 50, 50, 40],
})

# groupby(): Find the total calories_burned per member_tier, and separately 
# compute the mean duration_min for each workout_type and coach combination.

total_calories = fitness_logs.groupby("calories_burned").sum(numeric_only = True)
print(total_calories)
avg_duration = fitness_logs.groupby(["workout_type","coach"])["duration_min"].mean()
print(avg_duration)

# agg(): Group by workout_type and use named aggregation to compute 
# total_calories (sum of calories_burned), max_calories 
# (max of calories_burned), and avg_minutes (mean of duration_min).

group_agg_workout = fitness_logs.groupby("workout_type").agg(
    total_calories = ("calories_burned","sum"),
    max_calories = ("calories_burned","max"),
    avg_minutes = ("duration_min","mean")
)   
print(group_agg_workout)

# value_counts(): Count how many sessions each coach led, and check the 
# normalized proportions (normalize=True) of each member_tier.
counting_sessions = fitness_logs["coach"].value_counts()
print(counting_sessions)
counting_proportions = fitness_logs["member_tier"].value_counts(normalize=True)
print(counting_proportions)

# pivot_table(): Create a pivot table with member_tier as rows, workout_type 
# as columns, calories_burned as values, and "mean" as aggfunc 
# (with fill_value=0).

create_summary_table = fitness_logs.pivot_table(
    index="member_tier",
    columns="workout_type",
    values="calories_burned",
    aggfunc="mean",
    fill_value= 0 
)

print(create_summary_table)
