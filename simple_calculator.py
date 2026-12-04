# Simple Calculator
# CodeOrbit Tech - Python Programming Internship
# This program performs basic arithmetic operations.

try:
    # Get two numbers from the user.
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Display the available arithmetic operations.
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    # Read the user's operation choice.
    choice = input("Enter your choice (1-4): ")

    # Perform the selected arithmetic operation.
    if choice == "1":
        result = num1 + num2
        print("Result:", result)

    elif choice == "2":
        result = num1 - num2
        print("Result:", result)

    elif choice == "3":
        result = num1 * num2
        print("Result:", result)

    elif choice == "4":
        # Prevent division by zero.
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print("Result:", result)

    else:
        # Handle an operation choice outside the available options.
        print("Invalid choice. Please select a number from 1 to 4.")

except ValueError:
    # Handle inputs that cannot be converted to numbers.
    print("Invalid input. Please enter valid numbers.")

except Exception as error:
    # Handle any other unexpected errors.
    print("An unexpected error occurred:", error)
