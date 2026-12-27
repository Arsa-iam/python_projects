# This is lesson 7 my brain is boiling
def calculate_total(savings, months):
    total = savings * months 
    return total 

def check_goal(total, goal):
    if total >= goal:
        return "Goal reached!"
    else:
        return "Keep working!"

savings = float(input("Enter savings per month in dollars: "))
month = int(input("How many month?"))
goal=5000

my_total = calculate_total(savings, month)
print("Total saved:", my_total)

message = check_goal(my_total, goal)
print(message)