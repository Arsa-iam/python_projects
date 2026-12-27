# Right, this is a new step forward a top. 
expenses = []

for month in range(1, 4):
    amount = float(input("Enter saving in dollars: "))
    expenses.append(amount)
print("History", expenses)
print("Count:", len(expenses))
print("First month:", expenses[0])
print("Last month:", expenses[-1])

total = 0.0
for amount in expenses:
    total = total + amount
    print("Saved:", amount, "-Total:", total)

    if total >=5000:
        print("Goal reached!")
    else:
        print("Keep working!")