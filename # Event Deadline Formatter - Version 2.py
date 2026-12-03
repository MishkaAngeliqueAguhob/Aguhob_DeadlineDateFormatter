# Event Deadline Formatter - Version 2
# Formats event title and uses the datetime module to format the deadline

import datetime

# 1. Ask for event details
event_title = input("Enter event title: ")
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

# 2. Format the event title and create a date object
formatted_title = event_title.strip().upper()
deadline = datetime.date(year, month, day)

# 3. Extract readable date components using strftime()
month_name = deadline.strftime("%B")      # Full month name (e.g., June)
weekday_name = deadline.strftime("%A")    # Full weekday name (e.g., Wednesday)
readable_date = f"{month_name} {deadline.day}, {deadline.year}"

# 4. Display formatted output
print("\nFormatted Output:")
print(f"Event: {formatted_title}")
print(f"Date: {readable_date}")
print(f"Year: {deadline.year}")
print(f"Month: {month_name}")
print(f"Day: {deadline.day}")
print(f"Weekday: {weekday_name}")