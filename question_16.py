# Q16. Write a Python program using functions and loops to generate Fibonacci numbers up to N and store only even Fibonacci numbers in a list.
def generate_fibonacci(n):
    fib_sequence = []
    a, b = 0, 1
    while a <= n:
        if a % 2 == 0:
            fib_sequence.append(a)
        a, b = b, a + b
    return fib_sequence
# Main program
N = int(input("Enter the value of N to generate Fibonacci numbers up to: "))
even_fibonacci_numbers = generate_fibonacci(N)
print(f"Even Fibonacci numbers up to {N}: {even_fibonacci_numbers}")
#--------------------- output:---------------------
# Enter the value of N to generate Fibonacci numbers up to: 100
# Even Fibonacci numbers up to 100: [0, 2, 8, 34]
