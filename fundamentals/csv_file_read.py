import csv

# try:
#     path = "fundamentals/super_humans.csv"
#     with open(path, "r", newline="") as file:
#         reader = csv.reader(file)
#         content = list(reader)
# except FileNotFoundError:
#     print("File does not exists.")
# else:
#     print("File read succesfull.")
#     for row in content:
#         print(row)
# finally:
#     print("Program execution completed.")


path = "fundamentals/super_humans.csv"
with open(path, "r", newline="") as file:
    reader = csv.DictReader(file, delimiter="\t")
    for item in reader:
        print(item["Name"])
        print(item["Age"])
        print(item["Home Planet"])
        print("________")
