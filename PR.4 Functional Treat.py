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

    print("\nData Summary:")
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

    print("\n1. Ascending Order")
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

    print("\nDataset Statistics:")
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)
    print("Sum of all values:", total)
    print("Average value:", average)

data = []

print("Welcome to the Data Analyzer and Transformer Program!")

while True:

    print("\nMain Menu:")
    print("1. Input Data (1D Array)")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    try:
        choice = int(input("\nPlease enter your choice: "))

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
