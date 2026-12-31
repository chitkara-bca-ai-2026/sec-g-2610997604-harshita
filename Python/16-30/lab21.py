import os

filename = "document.txt"

if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("Artificial Intelligence is transforming modern industries.\n")
        file.write("Python provides powerful libraries for text processing and data analysis.\n")
        file.write("Developers use file handling to store and retrieve persistent records.\n")
        file.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

def get_document_statistics(filename):
    with open(filename, "r") as file:
        lines = file.readlines()
    line_count = len(lines)
    word_count = 0
    char_count = 0
    for line in lines:
        word_count += len(line.split())
        char_count += len(line)
    return line_count, word_count, char_count

def display_document(filename):
    with open(filename, "r") as file:
        lines = file.readlines()
    print(f"Document Preview ({filename})")
    for i, line in enumerate(lines, 1):
        print(f"{i} | {line.rstrip()}")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        lines, words, chars = get_document_statistics(filename)
        print("DOCUMENT REPORT")
        print(f"Target File      : {filename}")
        print(f"Total Lines      : {lines}")
        print(f"Total Words      : {words}")
        print(f"Total Characters : {chars}")

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1 to 3.")
