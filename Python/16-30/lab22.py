import os

filename = "report.txt"

if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("Annual Technology and AI Progress Report.\n")
        file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
        file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
        file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
        file.write("The company plans further investments in AI research and machine learning.\n")

def search_keyword(filename, keyword):
    total_matches = 0
    with open(filename, "r") as file:
        for i, line in enumerate(file, start=1):
            count = line.lower().count(keyword.lower())
            if count > 0:
                total_matches += count
                print(f"Line {i} ({count} match): {line.rstrip()}")
    print(f"[FOUND] Total occurrences of '{keyword}': {total_matches}")

def display_document(filename):
    with open(filename, "r") as file:
        for i, line in enumerate(file, start=1):
            print(f"{i} | {line.rstrip()}")

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")
        search_keyword(filename, keyword)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1 to 3.")
