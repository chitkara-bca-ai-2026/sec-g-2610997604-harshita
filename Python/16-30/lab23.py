import os

filename = "student_marks.txt"

if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")

def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")

def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("File not found.")
        return

    marks_list = []
    print("\n--- STUDENT MARKS LEDGER ---")
    print("No.\tStudent Name\tMarks Obtained")
    with open(filename, "r") as file:
        for i, line in enumerate(file, start=1):
            line = line.strip()
            if line:
                name, marks = line.split(",")
                marks = int(marks)
                marks_list.append(marks)
                print(f"{i}\t{name}\t\t{marks}")

    if marks_list:
        total_marks = sum(marks_list)
        avg = total_marks / len(marks_list)
        print(f"\nTotal Students : {len(marks_list)}")
        print(f"Total Marks    : {total_marks}")
        print(f"Class Average  : {avg:.2f}")

print("STUDENT MARKS FILE HANDLING TOOL")

while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)
    elif choice == "2":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks (0-100): "))
        if 0 <= marks <= 100:
            store_student(filename, name, marks)
        else:
            print("Invalid marks. Enter a value between 0 and 100.")
    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break
    else:
        print("Invalid choice.")