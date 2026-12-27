monthly = float(input("How much do you save per month in dollars? "))
months_left = int(input("How many month are left before the move?" ))

total = monthly * months_left
print("You will save before the move:", total)

if total >=5000:
    print("Great! You have a safety cushion for the move.")
elif total >=2000:
    print("Good, but we can push harder.")
else:
    print("Not enough. You need more income.")