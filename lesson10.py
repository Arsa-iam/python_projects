# And again I learn python, because I want to work distance
import json

profile = {
    "name": "Arseniy",
    "goal": 5000,
    "months": 7,
    "city": "Vietnam"
}

#save dict to JSON file
with open("profile.json", "w", encoding="utf-8") as file:
    json.dump(profile, file, ensure_ascii=False, indent=4)

    #read JSON file back into a dict
with open("profile.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)

print("Loaded profile:", loaded)
print("Goal:", loaded["goal"])
print("City:", loaded["city"])
