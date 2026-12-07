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



