#  Personal Journal Manager

## Project Overview

Personal Journal Manager is a simple, interactive, menu-driven
Python application designed to help users maintain their personal
journal entries.

The application allows users to add, view, search, and delete
journal entries using Python file handling operations.

This project demonstrates Object-Oriented Programming (OOP),
file handling, exception handling, date and time management,
and Python's match-case statement.


## Features

### 1. Add a New Journal Entry
- Allows users to write personal journal entries.
- Automatically adds the current date and time.
- Saves entries permanently in a text file.
- Prevents empty journal entries.
- Uses append mode to preserve existing entries.

### 2. View All Journal Entries
- Displays all previously saved journal entries.
- Reads journal entries from `journal.txt`.
- Displays a message if the journal is empty.
- Handles missing files gracefully.

### 3. Search Journal Entries
- Allows searching using keywords or dates.
- Performs case-insensitive searching.
- Displays matching journal entries.
- Shows a message if no matching entry is found.

### 4. Delete All Journal Entries
- Allows users to delete all saved journal entries.
- Requests confirmation before deletion.
- Uses the `os` module for file deletion.
- Prevents accidental deletion through confirmation.

### 5. Exit Application
- Allows users to exit the application safely.
- Displays a goodbye message.

---



