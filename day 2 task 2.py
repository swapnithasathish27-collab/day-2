# Ask for the total bill amount (allow decimals)
total_bill = float(input("Enter the total bill amount: "))

# Ask for the number of people
num_people = int(input("Enter the number of people: "))

# Calculate the share per person
share_per_person = total_bill / num_people

# Output the result
print(f"Total Bill: {total_bill}. Each person pays: {share_per_person}")

# Bonus: verify the data types
print("Data types:")
print("total_bill:", type(total_bill))
print("num_people:")