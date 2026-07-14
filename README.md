# ✅ Command-Line To-Do List

A menu-driven to-do list application that saves tasks permanently to a text file, so nothing is lost when the program closes.

## What it does
- Shows a menu: View tasks, Add task, Remove task, Exit
- Saves all tasks to a `tasks.txt` file automatically
- Loads existing tasks when the program starts again
- Keeps running in a loop until the user chooses to exit

## Concepts practiced
- **File handling** (`open()`, reading/writing files)
- `while` loop for menu-driven programs
- Lists (`append()`, `pop()`, `enumerate()`)
- Functions for organizing code
- Exception handling (`try/except` for missing file)

## How to run it
```
python todo_list.py
```
Follow the on-screen menu (enter 1, 2, 3, or 4).

## Example interaction
```
===== TO-DO LIST MENU =====
1. View tasks
2. Add a task
3. Remove a task
4. Exit
Choose an option (1-4): 2
Enter new task: Finish AI assignment
Task added!
```

## What I learned
This was my first project that **saves data permanently** — a big step from earlier projects where everything disappeared once the program closed. Understanding file handling is a key skill for real-world programs.

---
*Created by Rahees Ali Imran — AI Student, University of Haripur*
