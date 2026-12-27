# Just do it brooooo
savings = float(input("How muchdo you save per month in dollars? "))
goal = 5000.0

total = 0.0
month = 0

while total < goal:
    month = month + 1
    total = total + savings
    print("Month", month, " -Total saved:", total)

    if total >= goal:
        print("Goal reached! You have safety cushion for the move.")
        break 
print("Calculation finished.")


