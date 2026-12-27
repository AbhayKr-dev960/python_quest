def greet(name): #here name is parameter.
    print(f"Hello {name}")

greet("Nolan") # here we passed Nolan as arguement.

def add(num1, num2):
    print(f"{num1} + {num2} = {num1 + num2}")

def _add(a, b):
    return a+b;

add(3,5)# this add function only display does not returns anything.
print(add(2,5))# this will print 7 and None as it return none
print(_add(2,5))# this will prints only 7 and as it returns the addition.



