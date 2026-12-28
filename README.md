# python-project
## PR.5 Object Oriented Programming

```python
print("--- Python OOP Project:Employee Management System ---")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    def __del__(self):
        pass


class Employee(Person):
    def __init__(self, name, age, employee_id=0, salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = 0
        self.set_salary(salary)

    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    def display(self):
        super().display()
        print("Employee ID:", self.get_employee_id())
        print("Salary:", self.get_salary())

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)

    def __del__(self):
        pass

persons = []
employees = []
managers = []

while True:
    
    print("\n========== Choose an operation: ==========")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
            try:
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
    
                person = Person(name, age)
                persons.append(person)
    
                print(f"Person created with name: {name} and age: {age}")
            except ValueError:
                print("Invalid age! Please enter a number.")
    
    elif choice == "2":
            try:
                name = input("Enter Name: ")
                age = input("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = float(input("Enter Salary: "))
    
                if salary < 0:
                    print("Salary cannot be negative!")
                    continue
    
                employee = Employee(name, age, emp_id, salary)
                employees.append(employee)
    
                print(f"Employee created with name: {name} , age: {age}, ID: {emp_id} and salary: {salary}")

    
            except ValueError:
                print("Invalid input! Please enter valid values.")
    
    elif choice == "3":
            try:
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                emp_id = input("Enter Employee ID: ")
                salary = float(input("Enter Salary: "))
                department = input("Enter Department: ")
    
                if salary < 0:
                    print("Salary cannot be negative!")
                    continue
    
                manager = Manager(name, age, emp_id, salary, department)
                managers.append(manager)
    
                print(f"Manager created with name: {name} , age: {age}, ID: {emp_id}, salary: {salary} and department: {department}")

            except ValueError:
                print("Invalid input! Please enter valid values.")

    elif choice == "4":
            print("\n========== Choose Details to Show ==========")
            print("1. Person Details")
            print("2. Employee Details")
            print("3. Manager Details")
    
            sub_choice = input("Enter your choice (1-3): ")
    
            if sub_choice == "1":
                if persons:
                    print("\n--- Person Details ---")
                    for person in persons:
                        person.display()
                        print("--------------------")
                else:
                    print("No Person records found!")
    
            elif sub_choice == "2":
                if employees:
                    print("\n--- Employee Details ---")
                    for employee in employees:
                        employee.display()
                        print("--------------------")
                else:
                    print("No Employee records found!")
    
            elif sub_choice == "3":
                if managers:
                    print("\n--- Manager Details ---")
                    for manager in managers:
                        manager.display()
                        print("--------------------")
                else:
                    print("No Manager records found!")
    
            else:
                print("Invalid choice!")

    elif choice == "5":
        print("Exiting the system. All resources have been freed.\n\n Goodbye!")
        break
    else:
        print("Invalid choice! Please select 1-5.")
```

## PR.4 Functional Treat.py

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def dataset_statistics(data):
    total = sum(data)
    average = total / len(data)
    return total, average, min(data), max(data)


def input_data():
    numbers = input("Enter numbers separated by spaces: ")
    return list(map(int, numbers.split()))


def display_summary(data):
    if not data:
        print("Please input data first!")
        return

    total, average, minimum, maximum = dataset_statistics(data)

    print("\\nData Summary:")
    print("Total elements:", len(data))
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)
    print("Sum of all values:", total)
    print("Average value:", average)


def calculate_factorial():
    try:
        num = int(input("Enter a number to calculate factorial: "))

        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial of", num, "is", factorial(num))

    except ValueError:
        print("Please enter a valid integer!")


def filter_data(data):
    if not data:
        print("Please input data first!")
        return

    threshold = int(input("Enter threshold value: "))

    filtered_data = list(filter(lambda x: x >= threshold, data))

    print("Filtered Data:", filtered_data)


def sort_data(data):
    if not data:
        print("Please input data first!")
        return

    print("\\n1. Ascending Order")
    print("2. Descending Order")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Sorted Data (Ascending):", sorted(data))

    elif choice == "2":
        print("Sorted Data (Descending):", sorted(data, reverse=True))

    else:
        print("Invalid sorting choice!")


def display_statistics(data):
    if not data:
        print("Please input data first!")
        return

    total, average, minimum, maximum = dataset_statistics(data)

    print("\\nDataset Statistics:")
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)
    print("Sum of all values:", total)
    print("Average value:", average)


data = []

print("Welcome to the Data Analyzer and Transformer Program!")

while True:

    print("\\nMain Menu:")
    print("1. Input Data (1D Array)")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    try:
        choice = int(input("\\nPlease enter your choice: "))

        if choice == 1:
            try:
                data = input_data()
                print("Data has been stored successfully!")
                print("1D Array:", data)
            except ValueError:
                print("Invalid input! Please enter integers only.")

        elif choice == 2:
            display_summary(data)

        elif choice == 3:
            calculate_factorial()

        elif choice == 4:
            try:
                filter_data(data)
            except ValueError:
                print("Please enter a valid threshold!")

        elif choice == 5:
            sort_data(data)

        elif choice == 6:
            display_statistics(data)

        elif choice == 7:
            print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 7.")

    except ValueError:
        print("Invalid input! Please enter a numeric choice.")
```
 
 ## Collection manipulator

 ```python
 print("=" * 40)
print("WELCOME TO THE STUDENT DATA ORGANIZER!")
print("=" * 40)

students = {}

subjects_offered = ["Math", "Science", "English"]

while True:
    print("\nSelect an Option:")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    match choice:

        case "1":
            print("\n----- ENTER STUDENT DETAILS -----")

            student_id = input("Student ID: ")

            if student_id in students:
                print("Student ID already exists!")
                continue

            name = input("Name: ")
            age = input("Age: ")
            grade = input("Grade: ")
            dob = input("DOB (YYYY-MM-DD): ")
            subjects = input("Subjects (comma-separated): ")

            students[student_id] = {
                "Name": name,
                "Age": age,
                "Grade": grade,
                "DOB": dob,
                "Subjects": subjects
            }

            print("\nStudent added successfully!")

        case "2":
            print("\n----- DISPLAY ALL STUDENTS -----")
            if not students:
                print("No student records found!")
            else:
                for student_id, details in students.items():
                    print(f"\nStudent ID: {student_id}")
                    for key, value in details.items():
                        print(f"{key}: {value}")
        case "3":
            print("\n----- UPDATE STUDENT INFORMATION -----")

            student_id = input("Enter Student ID to update: ")

            if student_id in students:
                print("Enter new details (press Enter to keep existing values):")

                for key in students[student_id]:
                    current_value = students[student_id][key]
                    new_value = input(f"{key} ({current_value}): ")

                    if new_value.strip():
                        students[student_id][key] = new_value

                print("\nStudent information updated successfully!")
            else:
                print("Student ID not found!")

        case "4":
            print("\n----- DELETE STUDENT -----")

            student_id = input("Enter Student ID to delete: ")

            if student_id in students:
                del students[student_id]
                print("Student deleted successfully!")
            else:
                print("Student ID not found!")

        case "5":
            print("\n----- SUBJECTS OFFERED -----")

            for subject in subjects_offered:
                print("-", subject)

        case "6":
            print("\nThank you for using the Student Data Organizer!")
            print("Exiting the program. Goodbye!")
            break

        case _:
            print("Invalid choice! Please select an option from 1 to 6.")
```