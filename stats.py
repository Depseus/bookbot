# Stats.py
# This here is for holding all the functions related to creating stats
# Ideally this will make the main.py script look more readable

def get_word_count(text):
    # Split given text by " " and returns a list of each word
    trimmed_text = text.split()
    # Takes the list of words, counts the amount of words, then returns it
    return len(trimmed_text)
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
# End of 'get_word_count' function


def get_char_count(text):
    # The dictionary that will be returned after the loop has gone through all characters
    char_count_dict = {}
    # A painstaking list of every char that may be in the text
    dict_list = [
                'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 
                'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 
                'w', 'x', 'y', 'z', '1', '2', '3', '4', '5', '6', '7',
                '8', '9', '!', '@', '#', '$', '%', '^', '&', '*', '(',
                ')', '-', '_', '=', '+', '[', '{', ']', '}', '|', '\\',
                ';', ':', '"', '\'', ',', '<', '.', '>', '/', '?', '`',
                ' ', '~', 'â', 'æ', 'ê', 'ë', 'ô'
                ]
    for char in dict_list:
        count = str(text.lower().count(char))
        char_count_dict[char] = int(count)
    return char_count_dict
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=--=-=-=-=-=--=-=


def sort_dictionary(dictionary):
    sorted_dict = dict(sorted(dictionary.items(), key=lambda item: item[1],reverse=True))
    for item in sorted_dict:
        print(f"{item}: {sorted_dict[item]}")
    