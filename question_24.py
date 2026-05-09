# Q24. Create a function for division of two numbers and use exception handling to validate inputs and avoid runtime errors.
def divide_numbers():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = num1 / num2
        print(f"The result of {num1} divided by {num2} is: {result}")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Error: Invalid input. Please enter numeric values.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
# Main program
divide_numbers()
#--------------------- output:---------------------
# Enter the first number: 10
# Enter the second number: 0
# Error: Division by zero is not allowed.
# Enter the first number: 10
# Enter the second number: five
# Error: Invalid input. Please enter numeric values.