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

