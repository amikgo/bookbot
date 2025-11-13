from stats import get_num_words
from stats import get_chars_dict
from stats import sorted_chars_list
import sys
def main():
        if len(sys.argv) < 2:
             print("Usage: python3 main.py <path_to_book>")
             sys.exit(1)
             
        book_path = sys.argv[1]
        file_content = get_book_text(book_path)
        num_words = get_num_words(file_content)
        chars = get_chars_dict(file_content)
        sorted_list = sorted_chars_list(chars)
        print_record(num_words,sorted_list, book_path)


def get_book_text(book_path):
    try:
        with open(book_path) as f:
            file_content = f.read()
        
            return file_content
    except:
        print("Book Path is not correct")
        sys.exit(1)


def print_record(num_words, sorted_list, book_path):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    for item in sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item["char"]}: {item["num"]}")

    print("============= END ===============")


main()    
    