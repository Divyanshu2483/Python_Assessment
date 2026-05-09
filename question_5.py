# Q5. Design a Python function that accepts a list of integers and returns the second largest and second smallest element without using built-in sorting functions.
def find_second_largest_and_smallest(numbers):
    if len(numbers) < 2:
        return "List must contain at least two elements."

    largest = second_largest = float('-inf')
    smallest = second_smallest = float('inf')

    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif largest > num > second_largest:
            second_largest = num

        if num < smallest:
            second_smallest = smallest
            smallest = num
        elif second_smallest < num < smallest:
            second_smallest = num

    if second_largest == float('-inf') or second_smallest == float('inf'):
        return "There is no distinct second largest or second smallest element."

    return second_largest, second_smallest  
# Main program
numbers = list(map(int, input("Enter a list of integers separated by spaces: ").split
()))
result = find_second_largest_and_smallest(numbers)  
if isinstance(result, tuple):
    print(f"Second Largest: {result[0]}, Second Smallest: {result[1]}")
else:    print(result)
#--------------------- output:---------------------         
# Enter a list of integers separated by spaces: 5 3 8 1 4
# Second Largest: 5, Second Smallest: 3
