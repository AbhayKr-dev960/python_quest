import os

path = os.path.join(os.path.dirname(__file__), "story.txt")
file = open(path, "w+")# this opens existing file or creat, open("path/file_name_with_type", mode).
file.write("Once, there was a boy named Tom Riddle who dreamed of becoming the greatest wizard ever.\n")
file.write("But his hunger for power turned him into the evil Dark Lord, Voldemort.\n")
file.write("One day, he heard a prophecy that a boy would be born who could destroy him.\n")
file.write("Fearing his death, Voldemort decided to kill that child.\n")
file.write("That child was Harry Potter, whose parents sacrificed their lives to save him.\n")
file.write("But Voldemort's curse failed, and Harry survived with a lightning-shaped scar.\n")
file.write("Years later, Harry discovers his past and learns that Voldemort is still after him.\n")
file.write("Now, he must face the very evil that destroyed his family.")
file.seek(0)# moves the file pointer to begining of the file.
print(file.read())
file.close()# saves and close the file.
print("File created and data saved succesfully.")
# file handling modes:
# "w": write the file or overwrite the existing file.
# "r": read the exisiting file.
# "a": append data to existing content.
# "x": creates a new file, throw error if it exists.
# "w+": write and read the file, overwrite the existing file.
# "r+": read and write the file.
# "a+": append and read.