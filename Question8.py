class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        # Store department and salary as a tuple
        self.details = (department, salary)

    def show_details(self):
        print("ID:", self.emp_id, "| Name:", self.name, "| Department:", self.details[0], "| Salary:", self.details[1])

# Dictionary to hold employee records
employee_dict = {}

# Add 3 employees manually or through loop
for i in range(3):
    print(f"\nEnter details for Employee {i+1}:")
    eid = input("Enter ID: ")
    ename = input("Enter Name: ")
    dept = input("Enter Department: ")
    sal = float(input("Enter Salary: "))
    
    # Create object and store it in dictionary
    emp_obj = Employee(eid, ename, dept, sal)
    employee_dict[eid] = emp_obj

print("\n--- Displaying All Employees ---")
for key in employee_dict:
    employee_dict[key].show_details()