# Employee Management System Using Python OOP
 
## Project Overview
 
The **Employee Management System** is a menu-driven, console-based Python application developed using **Object-Oriented Programming (OOP)** concepts.
 
The project demonstrates how Python classes and objects can be used to manage Person, Employee, and Manager records.
 
Users can create multiple records, store them in lists, and display their details through an interactive menu.
 
The primary objective of this project is to understand and implement fundamental OOP concepts such as **Inheritance, Encapsulation, Polymorphism, Constructors, Destructors, and Method Overriding**.
 
---
 
## Features
 
### 1️⃣ Create a Person
- Accepts the person's name and age.
- Creates an object of the `Person` class.
- Stores the object in a list.
- Allows multiple person records.
 
### 2️⃣ Create an Employee
- Accepts employee name, age, employee ID, and salary.
- Creates an object of the `Employee` class.
- Uses inheritance from the `Person` class.
- Protects sensitive attributes using encapsulation.
- Validates salary to prevent negative values.
- Stores employee objects in a list.
 
### 3️⃣ Create a Manager
- Accepts manager name, age, employee ID, salary, and department.
- Creates an object of the `Manager` class.
- Demonstrates multilevel inheritance.
- Stores manager objects in a separate list.
 
### 4️⃣ Show Details
Allows users to display previously created records.
 
Available options:
 
1. Person Details
2. Employee Details
3. Manager Details
 
- Displays all records of the selected category.
- Uses the `display()` method.
- Shows a message if no records are available.
 
### 5️⃣ Exit
- Allows users to exit the application.
- Terminates the menu loop.
 
---

 
### 🔹 Person Class
 
The base class containing common attributes.
 
**Attributes:**
- `name`
- `age`
 
**Methods:**
- `__init__()`
- `display()`
- `__del__()`
 
### 🔹 Employee Class
 
Inherits from the `Person` class.
 
**Attributes:**
- `name`
- `age`
- `__employee_id`
- `__salary`
 
**Methods:**
- `__init__()`
- `get_employee_id()`
- `set_employee_id()`
- `get_salary()`
- `set_salary()`
- `display()`
- `__del__()`
 
### 🔹 Manager Class
 
Inherits from the `Employee` class.
 
**Additional Attribute:**
- `department`
 
**Methods:**
- `__init__()`
- `display()`
- `__del__()`
 
---
 