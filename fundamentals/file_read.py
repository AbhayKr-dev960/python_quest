with open("fundamentals/story.txt", "a+") as file:
    file.write("\nAnd so, Harry prepares for the final battle against Voldemort.")

    print(file.tell())

    file.seek(0)
    # seek(offset, whence)
    # offset = position/distance to move the file pointer.
    # whence = reference position:
    # 0 (default) = beginning of file
    # 1 = current position
    # 2 = end of file

   # print(file.read())#reads the file.
   # print(file.readlines())
