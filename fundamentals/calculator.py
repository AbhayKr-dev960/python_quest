history = []

while True:
    print("\n--- CALCULATOR ---")

    operator = input("Select (+, -, *, /, H for history, N to exit): ")

    if operator == "h":
        print("\n--- CALCULATION HISTORY ---")

        for item in history:
            print(item)

        continue
    if operator == "n":
        print("Goodbye...")
        break
    if operator not in ["+", "-", "*", "/"]:
        print("Invalid operator!")
        continue

    try:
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
                    print("Cannot divide by zero!")
                    continue
                result = a / b

        print(f"Result = {result}")

        history.append(f"{a} {operator} {b} = {result}")

    except ValueError:
        print("Please enter valid numbers!")