# Personal Journal Manager

A simple, command-line based Personal Journal Manager built in Python. This application allows users to easily record daily thoughts, view past entries with timestamps, search through notes, and manage their journal file directly from the terminal.

## Features
- **Add New Entries:** Automatically saves your journal entry with the exact current date and time (`[YYYY-MM-DD HH:MM:SS]`).
- **View All Entries:** Displays all saved journal records cleanly in the terminal.
- **Search Entries:** Quickly find specific entries using any keyword or date.
- **Delete All Entries:** Safely clears all journal entries with a confirmation prompt to prevent accidental deletion.
- **Error Handling:** Gracefully handles missing files or invalid menu inputs.

## How to Run
1. Make sure you have **Python 3** installed on your system.
2. Clone this repository or download the `journal_manager.py` file.
3. Open your terminal/command prompt in the project folder and run:
   ```bash
   python journal_manager.py
   ```

## Sample Output
Here is an example of how the application works in the terminal:

```text
Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

User Input:
1

Enter your journal entry:
Today I learned how to push code to GitHub and created my Python journal project!

Entry added successfully!

Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

User Input:
2

Your Journal Entries:
------------------------------
[2026-12-06 09:42:15]
Today I learned how to push code to GitHub and created my Python journal project!

Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit

User Input:
5

Thank you for using Personal Journal Manager. Goodbye!
```

## Note on AI Assistance
> **Disclaimer:** Approximately 50% of this codebase was developed with the assistance of Artificial Intelligence (AI) tools. AI was utilized to help structure the class-based architecture, optimize file-handling operations, and refine error-handling mechanisms. All core logic, requirements, testing, and final code integration were reviewed, verified, and customized by the author.
