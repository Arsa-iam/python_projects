# I want to sleep
goal = 5000

try:
    month =int(input("How many month"))
    per_month = goal / month
    print("Need per month:", per_month)
except ValueError:
    print("Error: enter a whole number (integer).")
except ZeroDivisionError:
    print("Error: months cannot be zerro.")