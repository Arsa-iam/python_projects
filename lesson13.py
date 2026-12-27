# This is my dream wjrk distance and travel
import json

FILE_NAME ="tracker.json"
GOAL = 5000.0

def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"total": 0.0, "history": []}

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def add_saving(data, amount):
        data["total"] = data["total"] + amount
        data["history"].append(amount)
        save_data(data)

def show_status(data):
    print("Total saved:", data["total"])
    print("Goal:", GOAL)
    if data["total"] >= GOAL:
        print("Goal reached!")
    else:
        print("Keep working!")

data = load_data()

while True:
    print("\n1 - Add savig")
    print("2 - Show status")
    print("0 - Exit")
    choice = input("Choose action: ")

    if choice == "1":
        try:
            amount = float(input("Enter amounth in dollars: "))
            add_saving(data, amount)
            print("Saved successfully.")
        except ValueError:
            print("Error: enter a number.")
    elif choice =="2":
        show_status(data)
    elif choice =="0":
        save_data(data)
        print("Bye!")
        break
    else:
        print("Unknown command.")