import calendar

def get_weekday_name(year, month, day):
    
    weekday_number = calendar.weekday(year, month, day)
    
    
    weekdays = [
        "Dushanba",
        "Seshanba",
        "Chorshanba",
        "Payshanba",
        "Juma",
        "Shanba",
        "Yakshanba"
    ]
    
    return weekdays[weekday_number]


print(get_weekday_name(2020, 12, 24))  
print(get_weekday_name(2025, 1, 1))    
