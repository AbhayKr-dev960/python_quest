string = input("Enter a string: ")
print(string[2:5])#string[start = 1: stop: step = 1]
print(f"reversed string = {string[-1:-len(string)-1:-1]}")
print(f"reversed string is = {string[::-1]}")
print(string.upper())
print(string.lower())
print(string.capitalize())
print(string.title())
print(string.casefold())
print(string.count("a"))#counts the argument passed if it exists, .count(substring, start, end).
print(string.encode("ascii",errors="strict"))#converts string into bytes, default values = .encode("utf-8", errors = "strict")
print(string.strip())#removes spaces from both sides.
print(string.rstrip())#removes spaces from the right.
print(string.lstrip())#removes spaces from the left.
txt = "i love Cpp, and Cpp is cool programing language."
print(f"original txt: {txt}")
print(f"modified txt: {txt.replace("Cpp", "Python",2)}")# replaces the substring with new one, .replace(substring, new string, count)
split_text = txt.split(" ",2)#splits the string, .split(separator, maxsplit), .split(","), splits whereever coma occurs.
print(f"splitted txt = {split_text}")
print(" ".join(split_text))#.join(), joins the string.
print(txt.find("c"))#.find finds the string passed as arg,.find(substring, start, end). 
print(txt.rfind("l"))#.rfind finds the string passed as arg,.find(substring, start, end). 
print(string.startswith("a"))#.startwith(prefix, start, end), returns true if it starts with passed args else returns false
print(string.endswith("y"))#endwith(suffix, start, end),  returns true if it ends with passed args else returns false
try:
    print(f"found at index: {string.index("y")}")
except:
    print("Not found")
print(string.swapcase())# swapes the case if a = A.
print(string.isprintable())