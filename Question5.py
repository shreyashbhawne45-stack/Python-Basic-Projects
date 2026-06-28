def student_database():
    database = {}  # Dictionary to store data

    while True:
        print("\n--- Menu ---")
        print("1. Add student")
        print("2. Search student by roll number")
        print("3. Display all students")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            try:
                roll = int(input("Enter Roll Number: "))
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                city = input("Enter City: ")

                # Save inside a nested dictionary
                student_info = {"name": name, "age": age, "city": city}
                database.update({roll: student_info})
                print("Student added successfully!")
            except ValueError:
                print("Error: Roll number and Age must be integers!")

        elif choice == "2":
            try:
                roll = int(input("Enter Roll Number to search: "))
                # Secure look up using .get()
                result = database.get(roll)
                if result is not None:
                    print("Student Found:", result)
                else:
                    print("Student roll number does not exist.")
            except ValueError:
                print("Error: Please enter a valid integer roll number.")

        elif choice == "3":
            if len(database) == 0:
                print("The database is empty.")
            else:
                print("All Students:", database)

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, choose numbers from 1 to 4.")

student_database()