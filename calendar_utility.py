# Date and Calendar Utility
import calendar
import datetime

try:
    # Ask the user for a year and month
    year = int(input("Enter a year: "))
    month = int(input("Enter a month (1-12): "))

    # Validate the month
    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12.")

    if year < 1:
        raise ValueError("Year must be greater than 0.")

    # Display the selected calendar
    print("\n--- Monthly Calendar ---")
    print(calendar.month(year, month))

    # Get today's date
    today = datetime.date.today()

    # Check if today falls in the selected month
    if today.year == year and today.month == month:
        print(
            f"Today is {calendar.month_name[month]} "
            f"{today.day}, {today.year}."
        )
    else:
        print(
            f"Today is not in {calendar.month_name[month]} "
            f"{year}."
        )

except ValueError as error:
    print(f"Invalid input: {error}")
