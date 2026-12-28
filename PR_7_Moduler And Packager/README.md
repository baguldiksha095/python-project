# Python Multi-Utility Toolkit

Python Multi-Utility Toolkit is a menu-driven command-line application developed using Python. It provides various utilities, including date and time management, mathematical calculations, random data generation, UUID generation, file handling, and Python module exploration. The project demonstrates core Python programming concepts such as functions, loops, conditional statements, exception handling, and standard library modules.

## Features

### 1. Date and Time Operations
- Display the current date, time, weekday, and formatted date/time.
- Calculate the absolute difference between two date/time values entered as `DD-MM-YYYY HH:MM:SS`.
- Format the current date/time in five predefined formats.
- Run a stopwatch using Enter to start and stop.
- Run a countdown timer in seconds.

**Note:** The date difference feature displays the total seconds accurately, but its displayed hours, minutes, and seconds are calculated from whole days only.

### 2. Mathematical Operations
- Calculate factorials for non-negative integers.
- Calculate compound interest and total amount using `A = P(1 + r/100)^t` (annual compounding).
- Calculate sine, cosine, and tangent for an angle entered in degrees.
- Calculate areas of circles, rectangles, triangles, and squares.

### 3. Random Data Generation
- Generate a random integer from 1 to 100.
- Generate a list of random integers from 1 to 100.
- Generate a password of a chosen length using letters, digits, and punctuation.
- Generate a six-digit numeric OTP.

**Security note:** Passwords and OTPs use Python's `random` module, which is not suitable for security-sensitive authentication or credential generation. Use `secrets` for those purposes.

### 4. Unique Identifier Generation
- Generate a UUID version 4 with `uuid.uuid4()`.
- Display its version and variant.

### 5. File Operations
- Create a new file (`x` mode).
- Write content to a file (`w` mode, overwrites existing content).
- Read a file (`r` mode).
- Append content to a file (`a` mode).

Files are opened with UTF-8 encoding. File paths are entered by the user; use care when writing to existing files.

### 6. Module Explorer
Use Python's `dir()` function to inspect attributes and methods of:
- `math`
- `random`
- `datetime`
- `time`
- `uuid`
- `string`

