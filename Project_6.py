from datetime import datetime
import os


class JournalManager:

    def __init__(self, filename="journal.txt"):
        self.filename = filename

    def add_entry(self):
        entry = input("Enter your journal entry:\n")
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        with open(self.filename, "a") as file:
            file.write(f"{timestamp}\n{entry}\n\n")
        print("\nEntry added successfully!\n")

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                content = file.read().strip()
                if not content:
                    print(
                        "No journal entries found. Start by adding a new"
                        " entry!\n"
                    )
                    return
                print("Your Journal Entries:")
                print("-" * 30)
                print(content + "\n")
        except FileNotFoundError:
            print(
                "Error: The journal file does not exist. Please add a new entry"
                " first.\n"
            )

    def search_entries(self):
        try:
            with open(self.filename, "r") as file:
                content = file.read().strip()

            keyword = input("Enter a keyword or date to search: ").strip()
            entries = content.split("\n\n")
            matches = [
                entry for entry in entries if keyword.lower() in entry.lower()
            ]

            if matches:
                print("\nMatching Entries:")
                print("-" * 30)
                for match in matches:
                    print(match + "\n")
            else:
                print(f"\nNo entries were found for the keyword: {keyword}.\n")
        except FileNotFoundError:
            print(
                "Error: The journal file does not exist. Please add a new entry"
                " first.\n"
            )

    def delete_entries(self):
        if not os.path.exists(self.filename):
            print("No journal entries to delete.\n")
            return

        confirm = (
            input("Are you sure you want to delete all entries? (yes/no): ")
            .strip()
            .lower()
        )
        if confirm == "yes":
            os.remove(self.filename)
            print("\nAll journal entries have been deleted.\n")
        else:
            print("\nDeletion cancelled.\n")


def main():
    manager = JournalManager()

    while True:
        print("Welcome to Personal Journal Manager!")
        print("Please select an option:\n")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nUser Input:\n").strip()
        print()

        if choice == "1":
            manager.add_entry()
        elif choice == "2":
            manager.view_entries()
        elif choice == "3":
            manager.search_entries()
        elif choice == "4":
            manager.delete_entries()
        elif choice == "5":
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please select a valid option from the menu.\n")


if __name__ == "__main__":
    main()

"""
------------------------
Note on AI Assistance:
Approximately 50% of this codebase was developed with the assistance of 
Artificial Intelligence (AI) tools. AI was utilized to help structure the 
class-based architecture, optimize file-handling operations, and refine 
error-handling mechanisms. All core logic, requirements, testing, and 
final code integration were reviewed, verified, and customized by the author.
"""
