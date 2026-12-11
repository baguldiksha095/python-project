# Function to calculate factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Function to return multiple dataset statistics
def dataset_statistics(data):
    total = sum(data)
    average = total / len(data)
    minimum = min(data)
    maximum = max(data)

    return total, average, minimum, maximum


# Main program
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

    choice = int(input("\nPlease enter your choice: "))

    if choice == 1:

        user_input = input("Enter numbers separated by spaces: ")

        data = list(map(int, user_input.split()))

        print("Data has been stored successfully!")
        print("1D Array:", data)

    elif choice == 2:

        if len(data) == 0:
            print("Please input data first!")

        else:
            total, average, minimum, maximum = dataset_statistics(data)
            print("\nData Summary:")
            print("Total elements:", len(data))
            print("Minimum value:", min(data))
            print("Maximum value:", max(data))
            print("Sum of all values:", sum(data))
            print("Average value:",total / len(data) )

    elif choice == 3:

        num = int(input("Enter a number to calculate factorial: "))

        if num < 0:
            print("Factorial is not defined for negative numbers.")

        else:
            print("Factorial of", num, "is", factorial(num))

    elif choice == 4:

        if len(data) == 0:
            print("Please input data first!")

        else:
            threshold = int(input("Enter threshold value: "))

            filtered_data = list(
                filter(lambda x: x >= threshold, data)
            )
            print("Filtered Data:", filtered_data)

    elif choice == 5:

        if len(data) == 0:
            print("Please input data first!")

        else:
            print("\n1. Ascending Order")
            print("2. Descending Order")

            sort_choice = int(input("Enter your choice: "))

            if sort_choice == 1:
                data.sort()
                print("Sorted Data (Ascending):", data)

            elif sort_choice == 2:
                data.sort(reverse=True)
                print("Sorted Data (Descending):", data)

            else:
                print("Invalid sorting choice!")

    elif choice == 6:

        if len(data) == 0:
            print("Please input data first!")

        else:
            total, average, minimum, maximum = dataset_statistics(data)

            print("\nDataset Statistics:")
            print("Minimum value:", minimum)
            print("Maximum value:", maximum)
            print("Sum of all values:", total)
            print("Average value:", average)
    elif choice == 7:

        print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
