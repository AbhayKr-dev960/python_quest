import os

# txt = ["name", "class", "age"]

# with open("fundamentals/student.txt", "w+") as file:
#     for item in txt:
#         file.write(f"{item}: {input(f'Enter your {item}: ')} \n")

#     file.flush()
#     file.seek(0)
#     print(file.read())

path = "fundamentals/story.txt"
if(os.path.exists(path)):
    print("Path exists")
    size = os.path.getsize(path)
    print(f"size of file story.txt: {size}")
else:
    print("Not found!")

old_name = "fundamentals/story.txt"
new_name = "fundamentals/harry_potter"
os.rename(old_name, new_name)
#print(os.path.basename(path)) #prints the file name.
#print(os.path.dirname(path)) #prints the dir name.
#os.remove(path) # removes/delets the file.
#os.mkdir(folder_name) # creates the new folder and if dir already exists then it raises the FileExistsError.
#os.makedirs("fundamentals/python/files/notes", exist_ok=True) # it created the nested dir and exist_ok = true, prevents the error if file already exists.
#os.listdir(path) # returns the names of files and directories inside a given directory. 
#os.getcwd() # returns the current working dir.
#os.chdir(path) # changes the dir.