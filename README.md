# python-project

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