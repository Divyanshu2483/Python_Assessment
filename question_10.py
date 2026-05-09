# Q10. Write a program to check whether a given string is a palindrome after removing spaces, punctuation marks, and converting all characters to lowercase.
import string

def is_palindrome(s):
    # Remove spaces and punctuation, and convert to lowercase
    s = s.replace(" ", "").translate(str.maketrans('', '', string.punctuation)).lower()
    # Check if the string is equal to its reverse
    return s == s[::-1]

# Test the function
test_string = "A man, a plan, a canal: Panama"
print(is_palindrome(test_string))  
# Output: True