import random

# Завдання 2
def get_numbers_ticket(min, max, quantity):
      # Validate: check all conditions at once
    if min < 1 or max > 1000 or min > max or quantity < 1 or quantity > (max - min + 1):
        return []

    # Generate unique random numbers AND sort them
    return sorted(random.sample(range(min, max + 1), quantity))

lottery_numbers = get_numbers_ticket(1, 49, 9)
print(f"Your lottery numbers: {lottery_numbers}")