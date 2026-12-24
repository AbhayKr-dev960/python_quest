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

    choice = input("\nContinue? (y/n): ").lower()

    if choice != "y":
        print("Exiting calculator. Goodbye!")
        break
