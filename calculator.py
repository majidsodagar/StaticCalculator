"""
Static Calculator in Python
============================
A simple calculator that performs basic arithmetic operations.
The user selects an operation and enters two numbers.
"""

def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the quotient of a divided by b."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def modulus(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        return "Error: Modulus by zero is not allowed."
    return a % b

def power(a, b):
    """Return a raised to the power of b."""
    return a ** b

def display_menu():
    """Display the calculator menu."""
    print("\n" + "=" * 40)
    print("        🧮  STATIC CALCULATOR  🧮")
    print("=" * 40)
    print("  Select an operation:")
    print("  1. Addition       ( + )")
    print("  2. Subtraction    ( - )")
    print("  3. Multiplication ( * )")
    print("  4. Division       ( / )")
    print("  5. Modulus        ( % )")
    print("  6. Power          ( ^ )")
    print("  7. Exit")
    print("=" * 40)

def get_number(prompt):
    """Prompt the user for a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠️  Invalid input. Please enter a numeric value.")

def main():
    """Main loop for the static calculator."""
    print("\nWelcome to the Static Calculator!")

    operations = {
        "1": ("Addition",       add),
        "2": ("Subtraction",    subtract),
        "3": ("Multiplication", multiply),
        "4": ("Division",       divide),
        "5": ("Modulus",        modulus),
        "6": ("Power",          power),
    }

    while True:
        display_menu()
        choice = input("  Enter your choice (1-7): ").strip()

        if choice == "7":
            print("\n  👋  Thank you for using the Static Calculator. Goodbye!\n")
            break

        if choice not in operations:
            print("  ⚠️  Invalid choice. Please select a number between 1 and 7.")
            continue

        op_name, op_func = operations[choice]

        print(f"\n  --- {op_name} ---")
        num1 = get_number("  Enter first number  : ")
        num2 = get_number("  Enter second number : ")

        result = op_func(num1, num2)

        # Format result: show as int if it's a whole number
        if isinstance(result, float) and result == int(result):
            result_display = int(result)
        else:
            result_display = result

        print(f"\n  ✅  Result: {num1} {op_name.lower()} {num2} = {result_display}")

if __name__ == "__main__":
    main()
