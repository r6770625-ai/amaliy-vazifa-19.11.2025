import datetime

def days_in_year(year):
    start = datetime.date(year, 1, 1)
    end = datetime.date(year + 1, 1, 1)
    return (end - start).days


print(f"2025 yilda {days_in_year(2025)} kun bor.")
