from datetime import datetime, timedelta

def get_upcoming_birthdays(users: list) -> list:
    today = datetime.today().date()
    upcoming_birthdays = []
    
    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)
        
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        
        # Check if the birthday is within the next 7 days (including today)
        if (birthday_this_year - today).days <= 7:
            # Check the day of the week (0 = Monday, 5 = Saturday, 6 = Sunday)
            day = birthday_this_year.weekday()
            
            # If birthday is on Saturday (5) or Sunday (6), move to Monday
            if day >= 5:
                birthday_this_year += timedelta(days=(7 - day))

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": birthday_this_year.strftime("%Y.%m.%d"),
            })
            
    return upcoming_birthdays            
            
# Example usage:
users = [
    {"name": "John Doe", "birthday": "1985.02.23"},
    {"name": "Jane Smith", "birthday": "1990.02.27"},
    {"name": "Alice Brown", "birthday": "1992.02.06"}
]

print("List of greetings for this week:", get_upcoming_birthdays(users))