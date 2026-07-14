# ================================================
# Command-Line To-Do List
# Author: Rahees Ali Imran
# Description: A to-do list app that saves tasks to a
# text file, so tasks are not lost when program closes.
# Concepts used: file handling, while loop, lists,
# functions, menu-driven program structure
# ================================================

FILENAME = "tasks.txt"


def load_tasks():
    """Reads tasks from the file and returns them as a list"""
    try:
        with open(FILENAME, "r") as file:
            # readlines() gets each line as a list item
            # strip() removes the extra newline character at the end
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        # If the file doesn't exist yet (first time running), start empty
        return []


def save_tasks(tasks):
    """Writes the current list of tasks back into the file"""
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks):
    """Displays all current tasks with numbers"""
    if not tasks:
        print("\nNo tasks yet! Add one.")
    else:
        print("\n----- Your Tasks -----")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


def main():
    tasks = load_tasks()  # load existing tasks when program starts

    # This while loop keeps showing the menu until user chooses to exit
    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Remove a task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            new_task = input("Enter new task: ")
            tasks.append(new_task)
            save_tasks(tasks)
            print("Task added!")

        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                task_num = int(input("Enter task number to remove: "))
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    save_tasks(tasks)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid task number.")

        elif choice == "4":
            print("Goodbye! Your tasks are saved.")
            break

        else:
            print("Invalid choice, please enter 1-4.")


if __name__ == "__main__":
    main()
