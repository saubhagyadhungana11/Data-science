import pandas as pd

hotel_bookings = pd.DataFrame({
    "booking_code": ["  HB-101 ", " HB-102", "HB-103  ", " hb-104", "HB-105 "],
    "guest_name": ["  anita gurung ", "ROHAN SHARMA", "deepa-lama", "  bikash_rai ", "SITA ADHIKARI"],
    "guest_email": [
        "anita@example.com",
        "rohan@travel.org",
        "deepa@example.com",
        "bikash@work.net",
        "sita@example.com",
    ],
    "check_in": ["2026-06-01", "2026-06-10", "2026-07-05", "2026-07-18", "2026-08-02"],
    "check_out": ["2026-06-04", "2026-06-12", "2026-07-10", "2026-07-19", "2026-08-06"],
    "room_rate_npr": [4500.0, 6200.0, 5000.0, 3800.0, 7100.0],
})

# Working with Dates: Convert check_in and check_out to datetime objects, 
# compute a nights column ((check_out - check_in).dt.days), extract 
# check_in_month using .dt.month, and filter bookings where nights is 
# greater than or equal to 3.

hotel_bookings["check_in"] = pd.to_datetime(hotel_bookings["check_in"])
hotel_bookings["check_out"] = pd.to_datetime(hotel_bookings["check_out"])


hotel_bookings["nights"] = (hotel_bookings["check_out"]-hotel_bookings["check_in"]).dt.days
hotel_bookings["check_in_month"] = hotel_bookings["check_in"].dt.month
print(hotel_bookings)
filter_hotel = hotel_bookings[hotel_bookings["nights"]>=3]
print(filter_hotel)

# String Operations: Clean booking_code (strip whitespace and uppercase), 
# format guest_name (strip whitespace, replace - and _ with spaces, and 
# convert to title case), extract email_domain from guest_email, and add a 
# boolean column is_example_email checking if guest_email contains 
# "example.com".

hotel_bookings["clean_string"] = (hotel_bookings["booking_code"].str.strip()
                                  .str.upper()
)
hotel_bookings["format_name"] = (hotel_bookings["guest_name"].str.strip()
                                 .str.replace("-"," ",regex=False)
                                 .str.replace("-"," ",regex=False)
                                 .str.title()
)

hotel_bookings["email_domain"] = hotel_bookings["guest_email"].str.split("@").str[1]
hotel_bookings["is_example_email"] = hotel_bookings["guest_email"].str.contains("example.com",regex=False)
print(hotel_bookings[["clean_string", "format_name", "email_domain", "is_example_email"]])

# set_index() and reset_index(): Set booking_code as the index into a new 
# DataFrame indexed_bookings, inspect a single booking with .loc[...], then 
# reset the index back into a column (reset_index()).

hotel_bookings["booking_code"] = hotel_bookings["booking_code"].str.strip()
indexed_bookings = hotel_bookings.set_index("booking_code")
print(indexed_bookings)
print(indexed_bookings.loc["HB-101"])

# Exporting CSV and Excel Files: Add a total_stay_npr column equal to 
# nights * room_rate_npr on your cleaned DataFrame, then export it to 
# clean_bookings.csv and clean_bookings.xlsx with index=False.

hotel_bookings["total_stay_npr"] = hotel_bookings["nights"] * hotel_bookings["room_rate_npr"]
print(hotel_bookings)
hotel_bookings.to_csv("clean_bookings.csv",index=False)
hotel_bookings.to_excel("clean_bookings.xlsx",index=False)


