import os

path = "fundamentals/story.txt"
try:
    if not os.path.exists(path):
        raise FileNotFoundError("File Does Not Exists.")
    with open(path, "r") as file:
        content = file.read()
except FileNotFoundError as e:
    print(f"File does not exists {e}.")
except PermissionError:
    print("Insufficient Permission.")
except OSError as e:
    print(f"Os Error {e}")
except NotADirectoryError as e:
    print(f"A part of path is not a directory {e}.")
except IsADirectoryError as e:
    print(f"It is a directory {e}.")
else:
    print("File read succesfully!")
    print(content)
finally:
    print("Program execution completed.")
