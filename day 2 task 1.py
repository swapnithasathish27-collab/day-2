# Ask for the user's name
name = input("What's your name? ")

# Ask for the user's current age
current_age = input("How old are you? ")

# Convert the age to an integer
current_age = int(current_age)

# Calculate the age in 2030 (current year is 2026, so add 4 years)
age_in_2030 = current_age + 4

# Output the result
print(f"Hey {name}, you will be {age_in_2030} years old in 2030!")
