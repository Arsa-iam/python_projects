# New day, New goal
profile = {"name": "Areniy", 
           "goal": 5000,
           "months": 7
           }

print("Name:", profile["name"])
print("Goal:", profile["goal"])

profile["city"] = "Vietnam"
profile["goal"] = 6000

print("City:", profile.get("city"))
print("Salary:", profile.get("salary", 0))
for key, value in profile.items():
    print(key, "->", value)