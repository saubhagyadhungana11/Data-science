import pandas as pd

books_db = pd.DataFrame({
    "book_id": [301, 302, 303, 304, 305],
    "title": ["Data Basics", "SQL Mastery", "Python Fast", "Cloud Notes", "Stats 101"],
    "price": [25.0, 40.0, 30.0, 50.0, 20.0],
    "copies_sold": [120, 85, 200, 45, 150],
    "format_code": ["PBK", "HBK", "EBK", "HBK", "PBK"],
    "draft_note": ["chk", "chk", "chk", "chk", "chk"],
})

# Create a new DataFrame books_clean without the draft_note column.
books_clean = books_db.drop(columns=["draft_note"])
print(books_clean)

# Add a revenue column equal to price * copies_sold.
books_clean = books_clean.assign(bonusscore=books_db["price"]*books_db["copies_sold"]) 
print(books_clean)

# Update price by increasing it by 5.0 where format_code == "HBK".
books_clean.loc[books_clean["format_code"]=="HBK","price"] += 5.0 
print(books_clean)
 
# Map format_code using {"PBK": "Paperback", "HBK": "Hardcover", 
# "EBK": "E-Book"} to create a format_name column.

mapping = {"PBK": "Paperback", "HBK": "Hardcover","EBK": "E-Book"
} 
books_clean["format_name"] = books_clean["format_code"].map(mapping)
print(books_clean)

# Use .apply() across rows (axis=1) to create a listing column formatted as 
# "<title> [<format_name>] - $<revenue>".

format_map = {"PBK": "Paperback", "HBK": "Hardback", "EBK": "E-book"}

books_db["listing"] = books_db.apply(
    lambda row: f"{row['title']} [{format_map[row['format_code']]}] - ${row['price'] * row['copies_sold']:.2f}",
    axis=1
)   

# Sort books_clean by revenue descending (ascending=False) and reset the index 
# (reset_index(drop=True)).

books_clean["revenue"] = books_clean["price"] * books_clean["copies_sold"]
sorting = books_clean.sort_values(
    by=["revenue"],
    ascending=[False],  
).reset_index(drop=True)
print(sorting)












