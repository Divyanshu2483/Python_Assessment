# Q17. Create a program that checks whether numbers entered by the user are Armstrong numbers using loops and conditional statements.
# Function to check if a number is an Armstrong number
def is_armstrong(num):
    num_str = str(num)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    return armstrong_sum == num

# Main program
N = int(input("Enter a number to check if it's an Armstrong number: "))
if is_armstrong(N):
    print(f"{N} is an Armstrong number.")
else:
    print(f"{N} is not an Armstrong number.")
#--------------------- output:---------------------
# Enter a number to check if it's an Armstrong number: 153
# 153 is an Armstrong number.
# Enter a number to check if it's an Armstrong number: 123
# 123 is not an Armstrong number.       
