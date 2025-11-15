import os, sys
from stats import get_word_count, get_char_count, sort_dictionary
root_directory = os.path.dirname(os.path.abspath(__file__))


# Takes give file path, reads the file, then returns it
def get_book_text(book_path):
    file_exists = os.path.exists(book_path)

    if file_exists:
        with open(book_path) as file:
            content = file.read()
        return content
    else:
        exit
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
# End of get_book_text function

def main():
    # Path is gathered from cli argument, if none is found, user is informed and script quits out
    try:
        target_file = sys.argv[1]
    except:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    if os.path.exists(target_file):
        print(f"Book at '{target_file}' exists!")
    else:
        print(f"Book at '{target_file}' does not exist!")
        sys.exit(1)
    print("<><><><><><><> BOOKBOT <><><><><><><>")
    print(f"Getting data from book in {target_file} . . .")

    # Get the text from the provided file
    full_text = get_book_text(target_file)
    
    # Get the word count in text file
    print("----------> Word Count <----------")
    word_count = get_word_count(full_text)
    print(f"Found {word_count} total words")

    # Display all the characters found in the book in descending count
    print("--------> Character Count <-------")
    char_count_dict = get_char_count(full_text)
    sort_dictionary(char_count_dict)
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
# End of main loop function


# Start the program
main()




