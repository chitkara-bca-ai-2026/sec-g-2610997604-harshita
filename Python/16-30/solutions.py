def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(base, exp=2):
    return base ** exp

def format_number(n):
    if n == int(n):
        return int(n)
    return n

history = []

while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. View History")
    print("8. Exit")

    choice = input("Enter choice (1-8): ")

    if choice in ["1", "2", "3", "4", "5"]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            res = add(a, b)
            op = "+"
        elif choice == "2":
            res = subtract(a, b)
            op = "-"
        elif choice == "3":
            res = multiply(a, b)
            op = "*"
        elif choice == "4":
            res = divide(a, b)
            op = "/"
        elif choice == "5":
            res = modulus(a, b)
            op = "%"

        if res is None:
            print("Error: Cannot divide by zero.")
        else:
            record = f"{format_number(a)} {op} {format_number(b)} = {format_number(res)}"
            print(record)
            history.append(record)

    elif choice == "6":
        base = float(input("Enter base: "))
        exp_input = input("Enter exponent (press Enter for 2): ")

        if exp_input == "":
            res = power(base)
            exp_val = 2
        else:
            exp_val = float(exp_input)
            res = power(base, exp_val)

        record = f"{format_number(base)} ^ {format_number(exp_val)} = {format_number(res)}"
        print(record)
        history.append(record)

    elif choice == "7":
        if len(history) == 0:
            print("No calculations yet.")
        else:
            for item in history:
                print(item)

    elif choice == "8":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Enter a number from 1 to 8.")
