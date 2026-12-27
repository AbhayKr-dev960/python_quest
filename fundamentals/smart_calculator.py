DIGITS = {
    "0": 0,
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
}
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}
PARENTHESES = ("(", ")")
WHITESPACE = (" ", "\t", "\r", "\n", "\f", "\v")


def parse_number(text):
    #Convert text such as '12' or '3.5' to a number.
    value = 0
    scale = 1
    has_dot = False
    has_digit = False  # a digit must appear before and after the dot

    for char in text:
        if char == ".":
            if has_dot or not has_digit:
                raise ValueError("Invalid number")
            has_dot = True
            has_digit = False
        else:
            value = value * 10 + DIGITS[char]
            has_digit = True
            if has_dot:
                scale *= 10

    if not has_digit:
        raise ValueError("Invalid number")

    return value / scale


def tokenize(expression):
    #Split the expression into numbers, operators and parentheses.
    tokens = []
    number = ""

    # The extra space makes sure the last number gets saved.
    for char in expression + " ":
        if char in DIGITS or char == ".":
            number += char
            continue

        if number:
            tokens += [parse_number(number)]
            number = ""

        if char in PRECEDENCE or char in PARENTHESES:
            tokens += [char]
        elif char not in WHITESPACE:
            raise ValueError("Invalid character in expression")

    if not tokens:
        raise ValueError("Empty expression")

    return tokens


def to_rpn(tokens):
    #Reorder tokens into Reverse Polish Notation (shunting-yard).
    output = []
    operators = []

    for token in tokens:
        if token == "(":
            operators += [token]

        elif token == ")":
            while operators and operators[-1] != "(":
                output += [operators[-1]]
                del operators[-1]

            if not operators:
                raise ValueError("Mismatched parentheses")
            del operators[-1]

        elif token in PRECEDENCE:
            while (
                operators
                and operators[-1] != "("
                and PRECEDENCE[operators[-1]] >= PRECEDENCE[token]
            ):
                output += [operators[-1]]
                del operators[-1]
            operators += [token]

        else:
            output += [token]

    while operators:
        if operators[-1] == "(":
            raise ValueError("Mismatched parentheses")
        output += [operators[-1]]
        del operators[-1]

    return output


def apply_operator(operator, left, right):
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    return left / right


def evaluate_rpn(tokens):
    stack = []

    for token in tokens:
        if token not in PRECEDENCE:
            stack += [token]
            continue

        if not stack[1:]:  # fewer than two values
            raise ValueError("Invalid expression")

        result = apply_operator(token, stack[-2], stack[-1])
        del stack[-2:]
        stack += [result]

    if not stack or stack[1:]:  # must be exactly one value
        raise ValueError("Invalid expression")

    return stack[0]


def calculate(expression):
    return evaluate_rpn(to_rpn(tokenize(expression)))


def is_exit(text):
    lowercase = {"E": "e", "X": "x", "I": "i", "T": "t"}
    word = ""

    for char in text:
        word += lowercase[char] if char in lowercase else char

    return word == "exit"


def main():
    while True:
        expression = input("\nEnter calculation (or exit): ")

        if is_exit(expression):
            break

        try:
            print("Result:", calculate(expression))
        except (ValueError, ArithmeticError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
