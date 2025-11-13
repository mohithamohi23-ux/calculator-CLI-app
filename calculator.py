# calculator.py
# Command-Line Calculator App

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def calculator():
    print("Welcome to the Python CLI Calculator!")
    print("Available operations: +  -  *  /")
    print("Type 'exit' to quit.\n")

    while True:
        operation = input("Enter operation (+, -, *, /) or 'exit' to quit: ").strip()

        if operation.lower() == 'exit':
            print("Goodbye! 👋")
            break

        if operation not in ['+', '-', '*', '/']:
            print("Invalid operation. Please choose +, -, *, or /.\n")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numeric values.\n")
            continue

        if operation == '+':
            result = add(a, b)
        elif operation == '-':
            result = subtract(a, b)
        elif operation == '*':
            result = multiply(a, b)
        elif operation == '/':
            result = divide(a, b)

        print(f"Result: {result}\n")

if __name__ == "__main__":
    calculator()
