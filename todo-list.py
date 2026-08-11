def show_menu():
    """Prints the user menu options."""
    print("\n--- TO-DO LIST ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")


def view_tasks(tasks):
    """Displays all current tasks with their index number."""
    if not tasks:
        print("\nYour to-do list is empty!")
        return

    print("\nYour Current Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def main():
    # This list will hold the tasks while the program runs
    todo_list = []

    while True:
        show_menu()
        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            view_tasks(todo_list)

        elif choice == "2":
            new_task = input("Enter the task description: ").strip()
            if new_task:
                todo_list.append(new_task)
                print(f"'{new_task}' has been added successfully.")
            else:
                print("Task cannot be empty.")

        elif choice == "3":
            view_tasks(todo_list)
            if not todo_list:
                continue

            try:
                task_num = int(input("Enter the number of the task to delete: "))
                # Convert 1-based user input to 0-based list index
                if 1 <= task_num <= len(todo_list):
                    removed = todo_list.pop(task_num - 1)
                    print(f"'{removed}' has been removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            print("\nGoodbye! Thanks for staying organized.")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 4.")


# This ensures the program runs when executing the file
if __name__ == "__main__":
    main()
