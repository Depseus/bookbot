import os
from stats import get_word_count, get_char_count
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
    # Can be changed for different books
    target_file = "/books/frankenstein.txt"
    # Gets the full path of where the books are stored    
    full_location = root_directory + target_file

    # Get the text from the provided file
    full_text = get_book_text(full_location)
    # Get the word count in text file
    word_count = get_word_count(full_text)
    print(f"Found {word_count} total words")

    char_count_dict = get_char_count(full_text)
    print(char_count_dict)




#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
# End of main loop function

main()




