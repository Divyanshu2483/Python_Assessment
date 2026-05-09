# Q26. Write a program to separate vowels and consonants from a sentence and store them in different lists.
# Function to separate vowels and consonants
def separate_vowels_consonants(sentence):
    vowels = 'aeiouAEIOU'
    vowel_list = []
    consonant_list = []

    for char in sentence:
        if char.isalpha():  # Check if the character is an alphabet
            if char in vowels:
                vowel_list.append(char)
            else:
                consonant_list.append(char)

    return vowel_list, consonant_list
# Main program
sentence = input("Enter a sentence: ")
vowels, consonants = separate_vowels_consonants(sentence)
print(f"Vowels in the sentence: {vowels}")
print(f"Consonants in the sentence: {consonants}")
#--------------------- output:---------------------
# Enter a sentence: Hello World
# Vowels in the sentence: ['e', 'o', 'o']
# Consonants in the sentence: ['H', 'l', 'l', 'W', 'r', 'l', 'd']
