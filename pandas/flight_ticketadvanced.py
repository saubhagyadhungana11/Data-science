import pandas as pd

flight_tickets = pd.DataFrame({
    "ticket_ref": ["  tk-501 ", " TK-502", "tk-503  ", "  Tk-504", "TK-505 "],
    "passenger_name": ["  nischal_karki ", "PRIYA THAPA", "sanjay-bhatta", "  kavita shrestha ", "MANOJ_GURUNG"],
    "passenger_email": [
        "nischal@flymail.com",
        "priya@example.com",
        "sanjay@corp.io",
        "kavita@example.com",
        "manoj@travel.org",
    ],
    "departure_date": ["2026-09-02", "2026-09-14", "2026-10-03", "2026-10-21", "2026-11-08"],
    "return_date": ["2026-09-06", "2026-09-16", "2026-10-10", "2026-10-22", "2026-11-13"],
    "base_fare_usd": [180.0, 240.0, 310.0, 150.0, 275.0],
})

# Working with Dates: Parse departure_date and return_date with 
# pd.to_datetime(), calculate trip_days 
# ((return_date - departure_date).dt.days), extract departure_day_name 
# using .dt.day_name(), and filter rows where trip_days is at least 4.

flight_tickets["departure_date"] = pd.to_datetime(flight_tickets["departure_date"])
flight_tickets["return_date"] = pd.to_datetime(flight_tickets["return_date"])
print(flight_tickets)

flight_tickets["trip_days"] = (flight_tickets["return_date"]-flight_tickets["departure_date"]).dt.days
flight_tickets["departure_date_name"] = flight_tickets["departure_date"].dt.day_name()
print(flight_tickets)
trip_time = flight_tickets[flight_tickets["trip_days"]>=4]
print(trip_time)

# set_index() and reset_index(): Set ticket_ref as the index in a DataFrame 
# indexed_tickets, look up one ticket with .loc[...], and then reset the 
# index (reset_index(drop=True) to discard it or reset_index() to keep it as 
# a column)
flight_tickets["ticket_ref"] = flight_tickets["ticket_ref"].str.strip()
indexed_tickets = flight_tickets.set_index("ticket_ref")
print(indexed_tickets)
print(indexed_tickets.loc["tk-501"])
print(indexed_tickets.reset_index(drop=True))

# Exporting CSV and Excel Files: Add a total_fare_usd column equal to 
# base_fare_usd * 1.1 (10% tax/fee), and export the resulting DataFrame to 
# clean_tickets.csv and clean_tickets.xlsx with index=False.

flight_tickets["total_fare_usd"] = flight_tickets["base_fare_usd"] * 1.1
print(flight_tickets)
flight_tickets.to_csv("clean_tickets_csv")
flight_tickets.to_excel("clean_tickets.xlsx")



