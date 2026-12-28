# Interactive Personal Data Collector

Interactive Personal Data Collector is a beginner-friendly Python command-line program that collects basic personal information and displays each value along with its Python data type and object ID. It also estimates the user's birth year from their age.

## Features

- **Personal Information:** Collects name, age, height in meters, and favorite number.
- **Data Types:** Demonstrates string, integer, and floating-point values.
- **Type Identification:** Displays each value's type using `type()`.
- **Object Identification:** Displays each value's object identity using `id()`.
- **Birth Year Estimation:** Calculates an approximate birth year using `2026 - age`.
- **Output Summary:** Prints the collected details and a closing message.

## Example Usage

```text
welcome to the interactive Personal Data Collector!
Please enter your name: Alex
Please enter your age: 20
Please enter your height in meters: 1.75
Please enter your favorite number: 7
Thank you! Here is the information we collected:
Name: Alex ...
Age: 20 ...
Height: 1.75 ...
Favorite Number: 7 ...
Your Birth year is approximately: 2006 (based on your age of 20 )
Thank you for using the Personal Data Collector.Goodbye!
```

The actual output includes `type()` and `id()` information beside each collected value. Object IDs vary between runs.

## Python Concepts Used

- Variables and basic data types (`str`, `int`, `float`)
- User input with `input()`
- Type conversion with `int()` and `float()`
- Console output with `print()`
- Built-in `type()` and `id()` functions
- Arithmetic operations

## Project Structure

```text
interactive-personal-data-collector/
├── main.py
└── README.md
```

