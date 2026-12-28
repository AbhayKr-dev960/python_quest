import json

try:
    path = "fundamentals/Planet.json"
    with open(path, "r") as file:
        planet_data = json.load(file)
except FileNotFoundError:
    print("File Not Found.")
else:
    print("Read succesfull.")
    print(planet_data)
    print(planet_data["Name"])
    print(planet_data["CommonSpecies"])
finally:
    print("Program execution succesfull.")
