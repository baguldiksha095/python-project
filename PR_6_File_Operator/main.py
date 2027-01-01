import os
from datetime import datetime

class JournalManager:

    def __init__(self, filename="journal.txt"):
        self.filename = filename

    def add_entry(self):

        print("\n--- Add a New Journal Entry ---")

        entry = input("Write your journal entry: ").strip()

        if not entry:
            print("Error: Journal entry cannot be empty!")
            return

        try:
            timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            with open(self.filename, "a") as file:
                file.write(f"\nDate and Time: {timestamp}\n")
                file.write(f"Entry: {entry}\n")
                file.write("-" * 50 + "\n")

            print("Journal entry added successfully!")

        except PermissionError:
            print("Error: Permission denied. Cannot write to the file.")

        except OSError as e:
            print("File operation error:", e)

    def view_entries(self):

        print("\n--- All Journal Entries ---")

        try:
            with open(self.filename, "r") as file:
                content = file.read()

                if content.strip():
                    print(content)
                else:
                    print("Journal is empty!")

        except FileNotFoundError:
            print("No journal entries found. Please add an entry first.")

        except PermissionError:
            print("Error: Permission denied. Cannot read the file.")

        except OSError as e:
            print("File operation error:", e)

    def search_entry(self):

        print("\n--- Search Journal Entry ---")

        keyword = input("Enter keyword or date to search: ").strip()

        if not keyword:
            print("Error: Search keyword cannot be empty!")
            return

        try:
            with open(self.filename, "r") as file:

                entries = file.read().split("-" * 50)

                found = False

                for entry in entries:
                    if keyword.lower() in entry.lower():

                        print("\nMatching Entry:")
                        print(entry.strip())
                        found = True

                if not found:
                    print("No matching journal entry found.")

        except FileNotFoundError:
            print("Journal file does not exist. Add an entry first.")

        except PermissionError:
            print("Error: Permission denied. Cannot search the file.")

        except OSError as e:
            print("File operation error:", e)

    def delete_entries(self):

        print("\n--- Delete All Journal Entries ---")

        if not os.path.exists(self.filename):
            print("Journal file does not exist.")
            return

        confirm = input(
            "Are you sure you want to delete all entries? (yes/no): "
        ).strip().lower()

        if confirm == "yes":

            try:
                os.remove(self.filename)
                print("All journal entries deleted successfully!")

            except PermissionError:
                print("Error: Permission denied. Cannot delete the file.")

            except OSError as e:
                print("File operation error:", e)

        elif confirm == "no":
            print("Delete operation cancelled.")

        else:
            print("Invalid confirmation! Please enter yes or no.")

def main():

    journal = JournalManager()

    print("=" * 50)
    print("       WELCOME TO PERSONAL JOURNAL MANAGER! ")
    print("=" * 50)

    while True:

        print("Please select an option:\n")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        match choice:
            case '1':
                journal.add_entry()
            case '2':
                journal.view_entries()
            case '3':
                journal.search_entry()
            case '4':
                journal.delete_entries()
            case '5':
                print("\nThank you for using personal Journal Manager.\nGoodbye!")
                break
            case default:
                print("Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
