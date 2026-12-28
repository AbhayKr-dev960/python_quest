brain_growth = [
    "HOW TO GROW NEW BRAIN CELLS:\n",
    "1. Learn new things.\n",
    "2. Take specific supplements\n",
    "---> i. Hesperidin\n",
    "---> ii. Fish oil\n",
    "---> iii. Lion's Mane\n",
    "3. DO EXCERCISE\n"
]
with open("fundamentals/neurogenesis.text","w+") as file:
    file.writelines(brain_growth)
    file.flush() #pushes the buffer data to underlying file and file remains open so we can continue writing, flush does not close the file.
    print(file.closed)# this will print false as file is still open.
    file.seek(0)
    print(file.read())
print(file.closed) # this will print true as with open("path/filename_with_type", mode) as file closes the file automaticaly.