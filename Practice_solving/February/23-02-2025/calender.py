import calendar

def display_calendar(year, month):
    print(calendar.month(year, month))

# Taking user input
year = int(input("Enter the year (YYYY): "))
month = int(input("Enter the month (1-12): "))

# Displaying the calendar
display_calendar(year, month)
