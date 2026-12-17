# Week 1 Python Basics - Simple Calculator Program
# This program accepts two numbers and an operator (+, -, *, /) from the user,
# performs the calculation, and handles division by zero and invalid operators.

print("=== Simple Python Calculator ===")

# Accept two numbers from the user and convert them to float (decimal numbers)
num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ").strip()
num2 = float(input("Enter the second number: "))

# Use if-elif-else statements to decide which operation to perform
if operator == "+":
    result = num1 + num2
    print("Result:", num1, "+", num2, "=", result)

elif operator == "-":
    result = num1 - num2
    print("Result:", num1, "-", num2, "=", result)

elif operator == "*":
    result = num1 * num2
    print("Result:", num1, "*", num2, "=", result)

elif operator == "/":
    # Check for division by zero before dividing
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        result = num1 / num2
        print("Result:", num1, "/", num2, "=", result)

else:
    # Handle any operator other than +, -, *, /
    print("Error: Invalid operator. Please use +, -, *, or /.")
