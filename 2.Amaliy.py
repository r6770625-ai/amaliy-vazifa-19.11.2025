import calendar

def display_year_calendar(year):
    
    cal = calendar.calendar(year, w=3, l=2, c=4)
    
    
    print(cal)


display_year_calendar(2025)
