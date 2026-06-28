class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []

    def add_mark(self, mark):
        # Validate that mark is between 0 and 100
        if mark < 0 or mark > 100:
            print("Invalid mark! Must be between 0 and 100.")
        else:
            self.marks_list.append(mark)

    def get_average(self):
        if len(self.marks_list) == 0:
            return 0
        return sum(self.marks_list) / len(self.marks_list)

    def display_info(self):
        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks_list)
        print("Average Mark:", self.get_average())

# Create one student object
s_name = input("Enter student name: ")
s_roll = input("Enter roll number: ")
student1 = Student(s_name, s_roll)

# Add 3 marks using input
for i in range(3):
    try:
        m = float(input("Enter a mark to add: "))
        student1.add_mark(m)
    except ValueError:
        print("Invalid numerical input.")

# Display all information
student1.display_info()