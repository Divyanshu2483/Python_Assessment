# Q32. Write a Python program that validates user age for voting eligibility and handles invalid numeric and non-numeric inputs gracefully.
def validate_age_for_voting():
    while True:
        try:
            age = int(input("Enter your age: "))
            if age < 0:
                raise ValueError("Age cannot be negative.")
            elif age < 18:
                print("You are not eligible to vote.")
            else:
                print("You are eligible to vote.")
            break
        except ValueError as ve:
            print(f"Invalid input: {ve}. Please enter a valid age.")
# Main program
validate_age_for_voting()
#--------------------- output:---------------------
# Enter your age: -5
# Invalid input: Age cannot be negative.. Please enter a valid age.
# Enter your age: abc
# Invalid input: invalid literal for int() with base 10: 'abc'. Please enter a valid age.
# Enter your age: 20
# You are eligible to vote.
