# Q33. Create a program that copies contents from one file to another and displays the total number of words copied.
def copy_file(source_file, destination_file):
    try:
        with open(source_file, 'r') as src:
            content = src.read()
            word_count = len(content.split())
        
        with open(destination_file, 'w') as dest:
            dest.write(content)
        
        print(f"Total number of words copied: {word_count}")
    except FileNotFoundError:
        print("Source file not found.")
    except Exception as e:
        print(f"An error occurred: {e}")    
# Main program
source = input("Enter the source file name: ")
destination = input("Enter the destination file name: ")
copy_file(source, destination)
#--------------------- output:---------------------
# Enter the source file name: source.txt
# Enter the destination file name: destination.txt
# Total number of words copied: 100
