count = 0
num = int(input("Enter the a numbber: "))
if(num == 0):
    print(f"{num} is not even nor odd.")
elif(num%2 == 0):
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")

for i in range(1,num+1): #range(start, stop, step)
    if(num % i == 0):
       count = count +1

if(count == 2):
    print(f"{num} is prime.")
else:
    print(f"{num} is composite.")