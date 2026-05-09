# Q23. Write a program to print a pyramid pattern of numbers and calculate the sum of all numbers printed in the pattern
def print_pyramid(n):
    total_sum = 0
    for i in range(1, n + 1):
        # Print spaces
        print(" " * (n - i), end="")
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
            total_sum += j
        print()  # New line after each row
    return total_sum
# Main program
N = int(input("Enter the number of rows for the pyramid: "))
sum_of_numbers = print_pyramid(N)
print(f"Sum of all numbers in the pyramid: {sum_of_numbers}")
#--------------------- output:---------------------
# Enter the number of rows for the pyramid: 5
#     1 
#    1 2 
#   1 2 3 
#  1 2 3 4 
# 1 2 3 4 5 
# Sum of all numbers in the pyramid: 25
