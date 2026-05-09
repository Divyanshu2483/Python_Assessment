# Q19. Write a function that accepts a list of integers and returns a new list containing factorial of only even numbers.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def factorial_of_evens(numbers):
    return [factorial(n) for n in numbers if n % 2 == 0]    
# Main program
input_numbers = list(map(int, input("Enter a list of integers separated by spaces: ").  split()))
result = factorial_of_evens(input_numbers)
print(f"Factorials of even numbers: {result}")  
#--------------------- output:---------------------
# Enter a list of integers separated by spaces: 1 2 3 4 5 6
# Factorials of even numbers: [2, 24, 720]
