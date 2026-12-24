histroy = []
i = 0
while True:
    print("\n--- CALCULATOR ---")

    operator = input("Select operator (+, -, *, /): ")

    if operator not in ["+", "-", "*", "/"]:
        print("Invalid operator!")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    match operator:
        case "+":
            result = a + b

        case "-":
            result = a - b

        case "*":
            result = a * b

        case "/":
            if b == 0:
                print("Error: Cannot divide by zero!")
                continue
            result = a / b

    print(f"Result = {result}")
    histroy.append(f"{a} {operator} {b} = {result}")

    choice = input("\nContinue? (y/n), for checking the histroy enter h: ").lower()

    if choice != "y" and choice != "h":
        print("Exiting calculator. Goodbye!")
        break
    elif choice == "h":
        print("---Calculation history---")
        for i in range(len(histroy)):
            print(histroy[i])

        
