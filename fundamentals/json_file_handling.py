import json

planets = {
    "Name": "Earth",
    "IsHabitable": "Yes",
    "Type": "Terrestrial",
    "CommonSpecies": ["Humans, Animals, Plants"],
}

try:
    path = "fundamentals/Planet.json"
    with open(path, "w") as file:
        json.dump(planets, file, indent=4)
except FileNotFoundError:
    print("File Not Found.")
else:
    print("json file created succesfully.")
finally:
    print("Program execution succesfull.")
