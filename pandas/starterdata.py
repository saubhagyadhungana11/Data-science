import pandas as pd

# 1. Two monthly loan batches (same columns, for concat)
loans_jan = pd.DataFrame({
    "loan_id": [1, 2, 3],
    "member_id": [101, 102, 103],
    "book_id": [11, 12, 13],
})

loans_feb = pd.DataFrame({
    "loan_id": [4, 5],
    "member_id": [102, 104],
    "book_id": [14, 11],
})

# concat(): Stack loans_jan and loans_feb vertically into all_loans with a 
# clean sequential index (ignore_index=True).

stack_work = pd.concat([loans_feb,loans_jan],ignore_index=True)
print(stack_work)

# 2. Member and book tables (for merge)
members = pd.DataFrame({
    "member_id": [101, 102, 103, 105],
    "name": ["Asha", "Bikram", "Sita", "Hari"],
    "branch": ["Kirtipur", "Kathmandu", "Lalitpur", "Kirtipur"],
})

books = pd.DataFrame({
    "book_id": [11, 12, 13, 14, 15],
    "title": [
        "Python Data Science",
        "SQL Fundamentals",
        "Algorithms Made Easy",
        "Statistics 101",
        "Linux Command Line",
    ],
    "author": ["N. Sharma", "R. Gurung", "P. Thapa", "S. Adhikari", "K. Maharjan"],
})

# merge(): Merge all_loans with members using a left join on member_id, and 
# merge the result with books on book_id to see loan details alongside member 
# and book info.

merge_loans = pd.merge(members,books,on="book_id",how="left")
print(merge_loans)















