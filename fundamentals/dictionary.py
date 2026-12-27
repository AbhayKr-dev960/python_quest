dictionary = {
    1:10,
    2:8,
    4:5
}
state = {
    1:"Nolan", #here 1 is key and value is Nolan.
    2:"Anissa",
    3:"Mark"
}
print(dictionary[1])
print("Top 3 stundets of 2026: ")
for key, value in state.items():
    print(f"{key}: {value}")
print("Top 3 stundets of 2027: ")
state[1] = "Mark"
state[2] = "Nolan"
state[3] = "Anissa"

for key, value in state.items():
    print(f"{key}: {value}")
#print(state.items())

#use full dictionary methods:
dict_methods = {
    # Accessing dictionary data
    ".keys()": "Returns all keys in the dictionary.",
    ".values()": "Returns all values in the dictionary.",
    ".items()": "Returns all key-value pairs as tuples.",
    ".get(key)": "Safely retrieves a value. Returns None if the key doesn't exist.",

    # Adding and updating data
    ".update()": "Adds new key-value pairs or updates existing ones.",
    ".setdefault(key, default)": "Returns the value if the key exists; otherwise, inserts the key with a default value.",

    # Removing data
    ".pop(key)": "Removes the specified key and returns its value.",
    ".popitem()": "Removes and returns the last inserted key-value pair.",
    ".clear()": "Removes all items from the dictionary.",

    # Copying dictionaries
    ".copy()": "Creates a shallow copy of the dictionary. Changes to the copy don't affect the original at the top level."
}
dict_operations = {
    "len(dict)": "Returns the total number of key-value pairs.",
    "key in dict": "Checks whether a key exists in the dictionary.",
    "key not in dict": "Checks whether a key does not exist.",
    "del dict[key]": "Deletes the specified key-value pair.",
    "dict()": "Creates a new dictionary.",
    "dict.fromkeys(keys, value)": "Creates a new dictionary using the given keys and a common value."
}

#declaring Nested dictionary 
students = {
    "student1":{
        "name":"Nolan",
        "class":"3rd Sem"
    },
    "student2":{
        "name":"Mark",
        "class":"3rd Sem"
    }
}
print(students["student2"]["name"])
print(students["student1"]["name"])
print(students["student1"].setdefault("marks",30))
#students["student1"].update({"marks":20})
print(students["student1"].items())
