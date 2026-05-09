# Q18. Develop a frequency counter that stores occurrence of each word from a paragraph into a dictionary and displays the most repeated word.
text = input("Enter a paragraph: ")
word_count = {}
for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1

most_repeated_word = max(word_count, key=word_count.get)
print(f"Most repeated word: '{most_repeated_word}' with {word_count[most_repeated_word]} occurrences.") 
# output example:
# Enter a paragraph: hello world hello python
# Most repeated word: 'hello' with 2 occurrences.