from datetime import datetime

#Завдання 1

def get_days_from_today(date: str) -> int:
    
    try:
        # Convert string to datetime object using the format YYYY-MM-DD
        given_date = datetime.strptime(date, "%Y-%m-%d")

        today = datetime.today()
        # Calculate difference between today and the given date
        difference = today - given_date
        return difference.days
    
    except ValueError as e:
        # Handle cases where the input string does not match the format
        raise ValueError(f"Incorrect date format. Expected 'РРРР-ММ-ДД'. Error: {e}")
    except Exception as e:
        # Catch other errors
        raise Exception(f"Unexpected error: {e}")
    
print(f"Difference: {get_days_from_today('2026-10-09')} days")