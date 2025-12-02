def get_expression_input():
    r"""Prompts the user to enter an arithmetic expression and returns it."""
    return input("Enter an expression: ")


def is_valid_expression(expression):
    r"""
    Checks if the given expression is valid for basic arithmetic.
    - Allows digits, operators (+, -, *, /), parentheses, and spaces.
    - Checks for balanced parentheses.
    - Checks for no consecutive operators.
    """
    import re

    # Allowed characters: digits, operators (+, -, *, /), parentheses, and spaces
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression):
        return False

    # Check for balanced parentheses
    balance = 0
    for char in expression:
        if char == "(":
            balance += 1
        elif char == ")":
            balance -= 1
        if balance < 0:
            return False
    if balance != 0:
        return False

    # Check for consecutive operators (e.g., "++", "--", "*-")
    if re.search(r"[-+*/]{2,}", expression):
        print("Error: Consecutive operators are not allowed.")
        return False

    # Check for operators immediately after an opening parenthesis or before a closing parenthesis
    if re.search(r"[(][*/+-]", expression) or re.search(r"[*/+-][)]", expression):
        print(
            "Error: Operators cannot be immediately after an opening parenthesis or before a closing parenthesis."
        )
        return False

    return True


def evaluate_expression(expression):
    """Evaluates a valid arithmetic expression safely."""
    try:
        # Using eval() is dangerous. We need to restrict its use.
        # A safer alternative would be to parse the expression manually
        # or use a library designed for safe expression evaluation.
        # For this exercise, we'll use a very limited eval to demonstrate.
        # Only allow literal_eval for basic types, not arbitrary expressions.

        # A more robust solution would involve parsing the expression into an AST
        # and then evaluating the AST, ensuring no malicious code can be executed.
        # For this simplified case, we're relying on is_valid_expression to filter
        # potentially dangerous inputs, but this is NOT sufficient for real-world apps.

        # This is a highly risky approach for real applications. Do not use in production.
        # A safer approach involves abstract syntax tree (AST) parsing and evaluation.
        return eval(expression)
    except ZeroDivisionError:
        raise ValueError("Error: Division by zero")
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {e}")


def display_result(result):
    """Displays the calculated result to the user."""
    print(f"Result: {result}")


def main():
    while True:
        try:
            expression = get_expression_input()
        except EOFError:
            print("Exiting calculator due to non-interactive input.")
            break

        if expression.lower() == "exit":
            break

        if is_valid_expression(expression):
            try:
                result = evaluate_expression(expression)
                display_result(result)
            except ValueError as e:
                print(e)
        else:
            print(
                "Error: Invalid expression. Please enter a valid arithmetic expression."
            )


if __name__ == "__main__":
    main()
