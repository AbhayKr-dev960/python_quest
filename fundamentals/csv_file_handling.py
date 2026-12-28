import csv
import os

super_humans = [
    ["Name", "Age", "Home Planet"],
    ["Kal-el", 21, "Krypton"],
    ["Nolan", 30, "Viltrum"],
    ["Peter", 20, "Earth"],
]
new_super_human = ["Thor", 1500, "Asgard"]
try:
    path = "fundamentals/super_humans.csv"

    os.makedirs("fundamentals", exist_ok=True)

    with open(path, "w", newline="") as file:
        writer = csv.writer(file, delimiter="\t")
        writer.writerows(super_humans)
        writer.writerow(new_super_human)

except PermissionError:
    print("Permission denied!")

except OSError as e:
    print("File system error:", e)

else:
    print("CSV file created successfully.")

finally:
    print("Program execution completed.")

## using dictionary-->
# super_humans = [
#     {"Name": "Kal-el", "Age": 21, "Home Planet": "Krypton"},
#     {"Name": "Nolan", "Age": 30, "Home Planet": "Viltrum"},
#     {"Name": "Peter", "Age": 20, "Home Planet": "Earth"},
# ]
# try:
#     path = "fundamentals/super_humans.csv"

#     os.makedirs("fundamentals", exist_ok=True)

#     with open(path, "w", newline="") as file:
#         fields = ["Name", "Age", "Home Planet"]
#         writer = csv.DictWriter(file, delimiter="\t", fieldnames=fields)
#         writer.writeheader()
#         writer.writerows(super_humans)

# except PermissionError:
#     print("Permission denied!")

# except OSError as e:
#     print("File system error:", e)

# else:
#     print("CSV file created successfully.")

# finally:
#     print("Program execution completed.")
