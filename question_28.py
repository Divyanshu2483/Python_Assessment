# multiple courses. Q28. Develop a menu-driven mathematical utility program using functions for factorial, prime checking, and Armstrong number checking.
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def is_armstrong(num):
    num_str = str(num)
    num_digits = len(num_str)
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    return armstrong_sum == num
def menu():
    while True:
        print("\nMathematical Utility Program")
        print("1. Factorial")
        print("2. Prime Checking")
        print("3. Armstrong Number Checking")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            n = int(input("Enter a number to find its factorial: "))
            print(f"Factorial of {n} is {factorial(n)}")
        elif choice == '2':
            num = int(input("Enter a number to check if it's prime: "))
            if is_prime(num):
                print(f"{num} is a prime number.")
            else:
                print(f"{num} is not a prime number.")
        elif choice == '3':
            num = int(input("Enter a number to check if it's an Armstrong number: "))
            if is_armstrong(num):
                print(f"{num} is an Armstrong number.")
            else:
                print(f"{num} is not an Armstrong number.")
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
if __name__ == "__main__":
    menu()  
#--------------------- output:---------------------
# Mathematical Utility Program
# 1. Factorial
# 2. Prime Checking
# 3. Armstrong Number Checking
# 4. Exit
# Enter your choice (1-4): 1
# Enter a number to find its factorial: 5
# Factorial of 5 is 120
# Mathematical Utility Program
# 1. Factorial
# 2. Prime Checking
# 3. Armstrong Number Checking
# 4. Exit
# Enter your choice (1-4): 2
# Enter a number to check if it's prime: 7
# 7 is a prime number.
