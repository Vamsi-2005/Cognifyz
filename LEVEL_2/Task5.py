# To work with files & check if file exists
import os

# Function to read a content of a file
def read_file(filename):
    if not os.path.exists(filename):
        print("❌ File not found.")
        return None
    with open(filename, "r") as file:
        return file.read()

# Function to count each word in the text
def count_words(text):
    word_dict = {}  # Use word_dict consistently

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation
    for i in "!@#$%^&*()[]{};:,./<>?\|`~-=_+\"'\n":
        text = text.replace(i, " ")

    words = text.split()

    for word in words:
        if word in word_dict:
            word_dict[word] += 1
        else:
            word_dict[word] = 1

    return dict(sorted(word_dict.items()))

# Function to display word count
def display_counts(word_count):
    if not word_count:
        print("No words found.")
        return

    print("\n--- Word Count Results ---")
    for word, count in word_count.items():
        print(f"{word} : {count}")

# Menu for user interaction
def main_menu():
    while True:
        print("\n--- Word Counter Menu ---")
        print("1. Read and count words from file")
        print("2. Exit")

        choice = input("Enter your choice (1 or 2): ")

        if choice == "1":
            filename = input("Enter filename: ")
            content = read_file(filename)
            if content is not None:
                counts = count_words(content)
                display_counts(counts)

        elif choice == "2":
            print("✅ Thank you!")
            break

        else:
            print("❌ Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main_menu()
