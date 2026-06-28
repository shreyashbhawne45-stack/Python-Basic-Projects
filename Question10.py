import math
import random

history = {}

while True:
    print("\n--- Smart Calculator Menu ---")
    print("1. Basic Arithmetic")
    print("2. Scientific Calculations")
    print("3. Generate Random Numbers")
    print("4. View History")
    print("5. Exit")
    
    choice = input("Choose an option (1-5): ")
    
    # Simple timestamp substitute using manual counter or text string
    timestamp = f"Calculation_{len(history) + 1}"

    if choice == "1":
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operation (+, -, *, /): ")
            num2 = float(input("Enter second number: "))
            
            if op == "+":
                res = num1 + num2
            elif op == "-":
                res = num1 - num2
            elif op == "*":
                res = num1 * num2
            elif op == "/":
                res = num1 / num2
            else:
                print("Invalid operator!")
                continue
                
            print("Result:", res)
            history[timestamp] = f"{num1} {op} {num2} = {res}"
        except ZeroDivisionError:
            print("Cannot divide by zero!")
        except ValueError:
            print("Please input valid numbers.")

    elif choice == "2":
        try:
            num = float(input("Enter number: "))
            print("Choose: 1 for Square Root, 2 for Log10")
            sub_choice = input("Your choice: ")
            
            if sub_choice == "1":
                res = math.sqrt(num)
                print("Square root:", res)
                history[timestamp] = f"Square root of {num} = {res}"
            elif sub_choice == "2":
                res = math.log10(num)
                print("Log10:", res)
                history[timestamp] = f"Log10 of {num} = {res}"
            else:
                print("Invalid operational choice.")
        except ValueError:
            print("Math Domain Error or invalid input text.")

    elif choice == "3":
        try:
            low = int(input("Enter lower bound: "))
            high = int(input("Enter upper bound: "))
            res = random.randint(low, high)
            print("Random number generated:", res)
            history[timestamp] = f"Random number between {low} and {high} = {res}"
        except ValueError:
            print("Please input integers only.")

    elif choice == "4":
        if len(history) == 0:
            print("No history records found.")
        else:
            print("\n--- Saved Calculations ---")
            for item in history:
                print(item, ":", history[item])

    elif choice == "5":
        print("Exiting calculator system.")
        break
    else:
        print("Invalid selection. Try again.")