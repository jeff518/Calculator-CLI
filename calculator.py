
# ==========================================
#        PYTHON CLI CALCULATOR
#        Elevate Labs Internship
# ==========================================

# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


# Main calculator function
def calculator():

    print("\n================================")
    print("       PYTHON CALCULATOR")
    print("================================")

    while True:

        print("\nSelect an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        # Exit condition
        if choice == '5':
            print("\nThank you for using the calculator!")
            break

        # Validate menu choice
        if choice not in ['1', '2', '3', '4']:
            print("\nInvalid choice! Please select 1-5.")
            continue

        # Get numbers from user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        except ValueError:
            print("\nInvalid input! Please enter numeric values.")
            continue

        # Perform calculation
        if choice == '1':
            result = add(num1, num2)
            operation = "+"

        elif choice == '2':
            result = subtract(num1, num2)
            operation = "-"

        elif choice == '3':
            result = multiply(num1, num2)
            operation = "*"

        elif choice == '4':
            result = divide(num1, num2)
            operation = "/"

        # Display result
        print("\n--------------------------------")
        print(f"Result: {num1} {operation} {num2} = {result}")
        print("--------------------------------")


# Program execution
if __name__ == "__main__":
    calculator()
