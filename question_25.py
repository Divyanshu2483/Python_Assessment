# Q25. Store word frequencies from a text file into a dictionary and display the top five most frequently used words.
from collections import Counter
# 1. Create file
with open('sample.txt', 'w') as f:
    f.write("hello world hello python programming python code code code")
# 2. Process data
with open('sample.txt', 'r') as f:
    text = f.read().lower()
    words = text.split()
    word_freq = Counter(words)
# 3. Output
top_five = word_freq.most_common(5)
print("Top 5 most frequently used words:")
for word, freq in top_five:
    print(f"{word}: {freq}")
#--------------------- output:---------------------
# Top 5 most frequently used words:
# code: 3
# hello: 2
# python: 2
# world: 1
# programming: 1
