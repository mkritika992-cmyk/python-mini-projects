print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? rs"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
bill_with_tip = bill * (1 + tip/100)
total_bill =  bill_with_tip
print(f"The total bill is: {total_bill}")
bill_per_Person = total_bill/people
print(f"Each person should pay: {bill_per_Person:.1f}")
# pushing to github


