import pandas as pd

df = pd.DataFrame(
    {
        "name": ["Aarav", "Maya", "Rohan", "Sita"],
        "age": [24, 29, 31, 22],
        "city": ["Kathmandu", "Pokhara", "Lalitpur", "Bhaktapur"],
        "score": [88.5, 92.0, 79.5, 95.0],
    },
    index=["u1", "u2", "u3", "u4"],
)
name_df = df[["name"]]
names = df["name"]
subset = df[["name", "score", "city"]]
first_two = df[0:2]
by_label_slice = df["u1":"u2"]
high_scorers = df[df["score"] >= 90]
print(high_scorers)
print(first_two)
print(by_label_slice)
print(subset)
print(name_df)
print(names)
# Single row by label -> Series
print(df.loc["u2"])

 # Specific rows and multiple columns by label
print(df.loc[["u1", "u4"], ["name", "score"]])

# Slice of rows (inclusive) and slice of columns (inclusive)
print(df.loc["u1":"u3", "age":"score"]) 

# Filter rows with condition + select specific columns
print(df.loc[df["city"] == "Kathmandu", ["name", "age"]]) 
# Filter rows with condition + select specific columns

# Single row by integer position -> Series
print(df.iloc[1])

# Specific rows and columns by integer position
print(df.iloc[[0, 3], [0, 3]])

# Slice of rows (0, 1) and slice of columns (1, 2)
print(df.iloc[0:2, 1:3])

# Single scalar value at row 2, column 1
print(df.iloc[2, 1])


