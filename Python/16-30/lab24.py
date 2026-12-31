import csv
import os

filename = "students_data.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerow([101, "Aman", "Python", 85])
        writer.writerow([102, "Riya", "Python", 92])
        writer.writerow([103, "Karan", "Python", 45])
        writer.writerow([104, "Neha", "Python", 78])
        writer.writerow([105, "Rohit", "Python", 38])
        writer.writerow([106, "Pooja", "Python", 62])

def read_all_students(filename):
    print("\n--- ALL ENROLLED STUDENTS ---")
    print("Roll No\tName\tSubject\tMarks")
    count = 0
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['RollNo']}\t{row['Name']}\t{row['Subject']}\t{row['Marks']}")
            count += 1
    print(f"\nTotal Records: {count}")

def filter_students_above_threshold(filename, threshold=50):
    print(f"\n--- STUDENTS WITH MARKS > {threshold} ---")
    print("Roll No\tName\tSubject\tMarks")
    count = 0
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row["Marks"]) > threshold:
                print(f"{row['RollNo']}\t{row['Name']}\t{row['Subject']}\t{row['Marks']}")
                count += 1
    print(f"\nQualified Students Count: {count}")

print("STUDENT RESULT ANALYSIS SYSTEM")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students(filename)
    elif choice == "2":
        filter_students_above_threshold(filename, 50)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("Invalid choice.")