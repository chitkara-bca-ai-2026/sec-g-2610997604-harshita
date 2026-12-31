import os

filename = "daily_log.txt"

if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("09:00 AM - System server startup verified.\n")
        file.write("10:30 AM - Morning attendance synchronized.\n")

def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")
    print(f"[SUCCESS] New entry logged to '{filename}'.")

def display_log(filename):
    with open(filename, "r") as file:
        lines = file.readlines()
    print("--- DAILY LOG BOOK ---")
    for i, line in enumerate(lines, 1):
        print(f"[{i:02d}] {line.strip()}")
    print(f"\nTotal Logged Entries: {len(lines)}")

while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == "2":
        display_log(filename)

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1 to 3.")
