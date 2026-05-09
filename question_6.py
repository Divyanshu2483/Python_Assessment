# Write a Python program to merge two lists, remove duplicate values, sort the final list in descending order, and display only those numbers that are divisible by both 3 and 5.
# Function to merge, remove duplicates, sort, and filter numbers
def process_lists(list1, list2):
    merged_list = list1 + list2
    unique_numbers = set(merged_list)
    sorted_numbers = sorted(unique_numbers, reverse=True)
    filtered_numbers = [num for num in sorted_numbers if num % 3 == 0 and num % 5 == 0]
    return filtered_numbers
# Main program
list1 = list(map(int, input("Enter the first list of integers separated by spaces:  ").split()))
list2 = list(map(int, input("Enter the second list of integers separated by spaces:  ").split()))
result = process_lists(list1, list2)
print(f"Numbers divisible by both 3 and 5 in descending order: {result}")   
#--------------------- output:---------------------
# Enter the first list of integers separated by spaces:  1 2 3
# Enter the second list of integers separated by spaces:  4 5 6 15 30
# Numbers divisible by both 3 and 5 in descending order: [30, 15

