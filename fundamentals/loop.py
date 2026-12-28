a = int(input("Enter a number: "))
fact = 1
for i in range(1, a + 1):
    fact = fact * i
print(f"Factorial of {a}! = {fact}")
rev = 0
while a > 0:
    digit = a % 10
    rev = rev * 10 + digit
    a = a // 10
print(f"reversed number is: {rev}")
