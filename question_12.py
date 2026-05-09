# students scoring below average. Q12. Develop a calculator program that handles division by zero, invalid inputs, and incorrect operations using multiple exception blocks.
def calculator():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            result = num1 / num2
        else:
            raise ValueError("Invalid operation")

        print(f"Result: {result}")

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError as ve:
        print(f"Error: {ve}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
# Main program
calculator()
#--------------------- output:---------------------
# Enter first number: 10    
# Enter second number: 0
# Enter operation (+, -, *, /): /
# Error: Division by zero is not allowed.