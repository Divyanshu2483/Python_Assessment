# Q20. Create a file processing program that handles file not found errors and counts total words, lines, and characters in a text file.
def count_file_contents(file_path):
    try:
        with open(file_path, 'r') as file:
            contents = file.read()
            word_count = len(contents.split())
            line_count = contents.count('\n') + 1
            char_count = len(contents)
            print(f"Total Words: {word_count}")
            print(f"Total Lines: {line_count}")
            print(f"Total Characters: {char_count}")
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
# Main program
file_path = input("Enter the path of the text file: ")
count_file_contents(file_path)
#--------------------- output:---------------------
# Enter the path of the text file: sample.txt
# Total Words: 100
# Total Lines: 10
# Total Characters: 500
# Enter the path of the text file: non_existent.txt
# Error: The file 'non_existent.txt' was not found.
