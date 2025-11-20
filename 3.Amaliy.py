import calendar

def set_start_day(start_day, year, month):
    
    calendar.setfirstweekday(start_day)
    
    
    calendar.prmonth(year, month)


set_start_day(6, 2025, 5)  
set_start_day(2, 2025, 5)  
