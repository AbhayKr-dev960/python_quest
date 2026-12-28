n = int(input("Enter a number: "))

factorial = 1
i = 1

while factorial < n:
    i += 1
    factorial *= i

if factorial == n:
    print("The number is:", i)
else:
    print("No exact factorial match exists.")