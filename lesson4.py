# I am still moving forward
months = int(input("How many months before the move? "))
savings = float(input("How much do you save per month in dollars? "))

total = 0.0

for month in range(1, months + 1):
    total = total + savings
    total = total + 50
    print("Month", month, "- Total saved:", total)

if total >= 5000:
    print("Great! You have a safety cushion fore the move.")
else:
    print("Not enough yet. Keep working!")