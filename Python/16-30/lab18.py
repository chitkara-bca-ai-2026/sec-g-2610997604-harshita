def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("Error: Please enter a non-negative integer.")
        else:
            print(f"[RESULT] Factorial of {n} ({n}!) = {factorial(n)}")

    elif choice == "2":
        terms = int(input("Enter number of terms to generate: "))
        if terms <= 0:
            print("Error: Please enter a positive integer.")
        else:
            series = []
            for i in range(terms):
                series.append(fibonacci(i))
            print(f"[RESULT] Fibonacci series ({terms} terms): {series}")

    elif choice == "3":
        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        break

    else:
        print("Invalid choice. Enter 1 to 3.")
