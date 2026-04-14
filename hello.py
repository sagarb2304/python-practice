from datetime import datetime

def get_today_date():
    return datetime.now().strftime("%A, %B %d, %Y %H:%M:%S")

print("Hello World")
print("Today's date:", get_today_date())
