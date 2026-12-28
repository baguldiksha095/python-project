# python-project
## PR.6 Moduler and Packager
```python
import datetime
import time
import math
import random
import string
import uuid


def datetime_operations():

    while True:
        print("\n========== DATE AND TIME OPERATIONS ==========")
        print("1. Display Current Date and Time")
        print("2. Calculate Difference Between Two Dates and Times")
        print("3. Format Date into Custom Format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            now = datetime.datetime.now()

            print("\nCurrent Date:", now.strftime("%d-%m-%Y"))
            print("Current Time:", now.strftime("%I:%M:%S %p"))
            print("Day:", now.strftime("%A"))
            print("Full Date and Time:",
                  now.strftime("%d %B %Y, %I:%M:%S %p"))

        elif choice == "2":

            try:
                date1 = input("Enter first date and time (DD-MM-YYYY HH:MM:SS): ")
                date2 = input("Enter second date and time (DD-MM-YYYY HH:MM:SS): ")

                d1 = datetime.datetime.strptime(
                    date1, "%d-%m-%Y %H:%M:%S"
                )

                d2 = datetime.datetime.strptime(
                    date2, "%d-%m-%Y %H:%M:%S"
                )

                difference = abs(d2 - d1)

                print("\nDifference Between Dates and Times:")
                print("Days:", difference.days)
                print("Hours:", difference.days * 24)
                print("Minutes:", (difference.days * 24) * 60)
                print("Seconds:", (difference.days * 24) * 3600 )
                print("Total Seconds:", difference.total_seconds())

            except ValueError:
                print("Invalid format! Please enter DD-MM-YYYY HH:MM:SS.")

        elif choice == "3":

            now = datetime.datetime.now()

            print("\n1. DD-MM-YYYY")
            print("2. YYYY/MM/DD")
            print("3. Day Month Year")
            print("4. Full Date and Time")
            print("5. Time in 12-Hour Format")

            format_choice = input("Select date format: ")

            formats = {
                "1": "%d-%m-%Y",
                "2": "%Y/%m/%d",
                "3": "%A, %d %B %Y",
                "4": "%d-%m-%Y %H:%M:%S",
                "5": "%I:%M:%S %p"
            }

            if format_choice in formats:
                print("Formatted Date:",
                      now.strftime(formats[format_choice]))
            else:
                print("Invalid choice!")

        elif choice == "4":

            input("\nPress ENTER to start stopwatch...")
            start = time.monotonic()

            input("Press ENTER to stop stopwatch...")
            end = time.monotonic()

            elapsed = end - start

            print("Stopwatch Time:", round(elapsed, 2), "seconds")

        elif choice == "5":

            try:
                seconds = int(input("Enter countdown time in seconds: "))

                if seconds <= 0:
                    print("Please enter a positive number.")
                    continue

                print("\nCountdown Started!")

                while seconds > 0:
                    print("Time Remaining:", seconds, "seconds")
                    time.sleep(1)
                    seconds -= 1

                print("Time's Up!")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "6":
            break

        else:
            print("Invalid choice! Please try again.")


def mathematical_operations():

    while True:
        print("\n========== MATHEMATICAL OPERATIONS ==========")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculation")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            try:
                num = int(input("Enter a number: "))

                if num < 0:
                    print("Factorial is not defined for negative numbers.")
                else:
                    print("Factorial:", math.factorial(num))

            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "2":

            try:
                principal = float(input("Enter principal amount: "))
                rate = float(input("Enter annual interest rate (%): "))
                years = float(input("Enter time in years: "))

                if principal < 0 or rate < 0 or years < 0:
                    print("Values cannot be negative.")
                    continue

                amount = principal * (1 + rate / 100) ** years
                interest = amount - principal

                print("\nCompound Interest:", round(interest, 2))
                print("Total Amount:", round(amount, 2))

            except ValueError:
                print("Please enter valid values.")

        elif choice == "3":

            try:
                angle = float(input("Enter angle in degrees: "))

                radians = math.radians(angle)

                print("\nSine:", round(math.sin(radians), 4))
                print("Cosine:", round(math.cos(radians), 4))
                print("Tangent:", round(math.tan(radians), 4))

            except ValueError:
                print("Please enter a valid angle.")

        elif choice == "4":

            while True:
                print("\n========== AREA CALCULATOR ==========")
                print("1. Circle")
                print("2. Rectangle")
                print("3. Triangle")
                print("4. Square")
                print("5. Back to Mathematical Menu")

                shape = input("Enter your choice: ")

                try:
                    if shape == "1":

                        radius = float(input("Enter radius: "))

                        if radius < 0:
                            print("Radius cannot be negative.")
                            continue

                        area = math.pi * radius ** 2
                        print("Area of Circle:", round(area, 2))

                    elif shape == "2":

                        length = float(input("Enter length: "))
                        width = float(input("Enter width: "))

                        if length < 0 or width < 0:
                            print("Dimensions cannot be negative.")
                            continue

                        area = length * width
                        print("Area of Rectangle:", area)

                    elif shape == "3":

                        base = float(input("Enter base: "))
                        height = float(input("Enter height: "))

                        if base < 0 or height < 0:
                            print("Dimensions cannot be negative.")
                            continue

                        area = 0.5 * base * height
                        print("Area of Triangle:", area)

                    elif shape == "4":

                        side = float(input("Enter side: "))

                        if side < 0:
                            print("Side cannot be negative.")
                            continue

                        area = side ** 2
                        print("Area of Square:", area)

                    elif shape == "5":
                        break

                    else:
                        print("Invalid choice!")

                except ValueError:
                    print("Please enter valid numbers.")

        elif choice == "5":
            break

        else:
            print("Invalid choice! Please try again.")


def random_data_generation():

    while True:
        print("\n========== RANDOM DATA GENERATION ==========")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            print("Random Number:", random.randint(1, 100))

        elif choice == "2":

            try:
                size = int(input("Enter list size: "))

                if size <= 0:
                    print("List size must be positive.")
                    continue

                numbers = [
                    random.randint(1, 100)
                    for _ in range(size)
                ]

                print("Generated Random List:", numbers)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "3":

            try:
                length = int(input("Enter password length: "))

                if length <= 0:
                    print("Password length must be positive.")
                    continue

                characters = (
                    string.ascii_letters
                    + string.digits
                    + string.punctuation
                )

                password = ''.join(
                    random.choices(characters, k=length)
                )

                print("Generated Password:", password)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":

            otp = ''.join(
                random.choices(string.digits, k=6)
            )

            print("Generated 6-Digit OTP:", otp)

        elif choice == "5":
            break

        else:
            print("Invalid choice! Please try again.")


def generate_unique_identifier():

    unique_id = uuid.uuid4()

    print("\n========== UNIQUE IDENTIFIER ==========")
    print("Generated UUID4:", unique_id)
    print("UUID Version:", unique_id.version)
    print("UUID Variant:", unique_id.variant)


def file_operations():

    while True:
        print("\n========== FILE OPERATIONS ==========")
        print("1. Create a New File")
        print("2. Write to a File")
        print("3. Read from a File")
        print("4. Append to a File")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            filename = input("Enter file name: ")

            try:
                with open(filename, "x", encoding="utf-8") as file:
                    print("New file created successfully!")

            except FileExistsError:
                print("File already exists!")

            except OSError as e:
                print("File Error:", e)

        elif choice == "2":

            filename = input("Enter file name: ")
            content = input("Enter content to write: ")

            try:
                with open(filename, "w", encoding="utf-8") as file:
                    file.write(content)

                print("Content written successfully!")

            except OSError as e:
                print("File Error:", e)

        elif choice == "3":

            filename = input("Enter file name: ")

            try:
                with open(filename, "r", encoding="utf-8") as file:
                    content = file.read()

                print("\n========== FILE CONTENT ==========")
                print(content)

            except FileNotFoundError:
                print("File does not exist!")

            except OSError as e:
                print("File Error:", e)

        elif choice == "4":

            filename = input("Enter file name: ")
            content = input("Enter content to append: ")

            try:
                with open(filename, "a", encoding="utf-8") as file:
                    file.write("\n" + content)

                print("Content appended successfully!")

            except OSError as e:
                print("File Error:", e)

        elif choice == "5":
            break

        else:
            print("Invalid choice! Please try again.")


def explore_module_attributes():

    modules = {
        "1": math,
        "2": random,
        "3": datetime,
        "4": time,
        "5": uuid,
        "6": string
    }

    print("\n========== MODULE EXPLORER ==========")
    print("The dir() function displays the available")
    print("attributes, methods, and functions of a module.")

    while True:

        print("\nSelect a module to explore:")
        print("1. Math Module")
        print("2. Random Module")
        print("3. Datetime Module")
        print("4. Time Module")
        print("5. UUID Module")
        print("6. String Module")
        print("7. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice in modules:

            selected_module = modules[choice]

            print("\nModule Name:", selected_module.__name__)
            print("\nAvailable Attributes and Methods:")

            for attribute in dir(selected_module):
                print(attribute)

            print("\nTotal Attributes:",
                  len(dir(selected_module)))

        elif choice == "7":
            break

        else:
            print("Invalid choice! Please try again.")


def main():

    while True:

        print("\n" + "=" * 45)
        print("Welcome to Multi-Utility Toolkit")
        print("=" * 45)

        print("Choose an option:")
        print("1. Date and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers")
        print("5. File Operations")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")

        print("=" * 45)

        choice = input("Enter your choice: ")

        if choice == "1":

            datetime_operations()

        elif choice == "2":

            mathematical_operations()

        elif choice == "3":

            random_data_generation()

        elif choice == "4":

            generate_unique_identifier()

        elif choice == "5":

            file_operations()

        elif choice == "6":

            explore_module_attributes()

        elif choice == "7":

            print("\nThank you for using Python Module Toolkit!")
            print("Program exited successfully.")
            break

        else:

            print("Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
```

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