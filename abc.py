'''# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    # Destructor
    def __del__(self):
        pass


# Employee Class (inherits Person)
class Employee(Person):
    def __init__(self, name, age, employee_id=0, salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = 0
        self.set_salary(salary)

    # Getter methods
    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    # Setter methods
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    # Display method
    def display(self):
        super().display()
        print("Employee ID:", self.get_employee_id())
        print("Salary:", self.get_salary())

    # Destructor
    def __del__(self):
        pass


# Manager Class (inherits Employee)
class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)

    # Destructor
    def __del__(self):
        pass


# Separate lists to store objects
persons = []
employees = []
managers = []


# Main Menu
while True:
    print("\n========== MAIN MENU ==========")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # CREATE PERSON
    if choice == "1":
        try:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            person = Person(name, age)
            persons.append(person)

            print("Person created successfully!")

        except ValueError:
            print("Invalid age! Please enter a number.")

    # CREATE EMPLOYEE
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

            print("Employee created successfully!")

        except ValueError:
            print("Invalid input! Please enter valid values.")

    # CREATE MANAGER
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

            print("Manager created successfully!")

        except ValueError:
            print("Invalid input! Please enter valid values.")

    # SHOW DETAILS
    elif choice == "4":
        print("\n========== SHOW DETAILS ==========")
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

    # EXIT PROGRAM
    elif choice == "5":
        print("Thank you! Exiting program...")
        break

    else:
        print("Invalid choice! Please select 1-5.")'''



print("--- Python OOP Project:Employee Management System ---")
# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    # Destructor
    def __del__(self):
        pass


# Employee Class (inherits Person)
class Employee(Person):
    def __init__(self, name, age, employee_id=0, salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = 0
        self.set_salary(salary)

    # Getter methods
    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    # Setter methods
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    # Display method
    def display(self):
        super().display()
        print("Employee ID:", self.get_employee_id())
        print("Salary:", self.get_salary())


    # Destructor
    def __del__(self):
        pass


# Manager Class (inherits Employee)
class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)

    # Destructor
    def __del__(self):
        pass

    # Separate lists to store objects
persons = []
employees = []
managers = []


# Main Menu
while True:

    print("\n========== Choose an operation: ==========")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # CREATE PERSON
    if choice == "1":
            try:
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
    
                person = Person(name, age)
                persons.append(person)
    
                print(f"Person created with name: {name} and age: {age}")
            except ValueError:
                print("Invalid age! Please enter a number.")
    
    # CREATE EMPLOYEE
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
    
    # CREATE MANAGER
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

    # SHOW DETAILS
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

    # EXIT PROGRAM
    elif choice == "5":
        print("Exiting the system. All resources have been freed.\n\n Goodbye!")
        break
    else:
        print("Invalid choice! Please select 1-5.")
    
