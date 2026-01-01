# Todo List Application
# Phase I Implementation

class Task:
    """Represents a single todo item with ID, description, and completion status."""

    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.id = task_id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "Complete" if self.completed else "Incomplete"
        return f"{self.id:3d} | {status:11s} | {self.description}"


class TodoApp:
    """Main application class managing tasks in memory."""

    def __init__(self):
        self.tasks = {}  # Dictionary mapping ID to Task objects
        self.next_id = 1  # Auto-incrementing ID counter

    def get_next_id(self) -> int:
        """Generate and return the next available task ID."""
        current_id = self.next_id
        self.next_id += 1
        return current_id

    def add_task(self, description: str) -> int:
        """Add a new task with the given description and return its ID."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task_id = self.get_next_id()
        task = Task(task_id, description.strip())
        self.tasks[task_id] = task
        return task_id

    def get_all_tasks(self):
        """Return all tasks as a list."""
        return list(self.tasks.values())

    def get_task(self, task_id: int) -> Task:
        """Get a specific task by ID."""
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        return self.tasks[task_id]

    def update_task(self, task_id: int, new_description: str) -> bool:
        """Update a task's description."""
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty")

        task = self.get_task(task_id)
        task.description = new_description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        del self.tasks[task_id]
        return True

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete."""
        task = self.get_task(task_id)
        task.completed = True
        return True

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete."""
        task = self.get_task(task_id)
        task.completed = False
        return True

    def is_empty(self) -> bool:
        """Check if the task list is empty."""
        return len(self.tasks) == 0


def display_menu():
    """Display the main menu options."""
    print("\nTodo List Application")
    print("=====================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print()


def get_user_choice() -> str:
    """Get and validate user menu choice."""
    try:
        choice = input("Enter your choice (1-7): ").strip()
        return choice
    except (EOFError, KeyboardInterrupt):
        return "7"  # Treat as exit


def validate_task_id(task_id_str: str) -> int:
    """Validate and convert task ID string to integer."""
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        return task_id
    except ValueError:
        raise ValueError(f"'{task_id_str}' is not a valid task ID")


def input_with_validation(prompt: str, validator_func=None):
    """Get user input with optional validation."""
    while True:
        try:
            user_input = input(prompt).strip()
            if validator_func:
                return validator_func(user_input)
            return user_input
        except ValueError as e:
            print(f"Error: {e}")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
            return None


def main():
    """Main application loop."""
    app = TodoApp()

    print("Welcome to the Todo List Application!")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            # Add Task
            description = input("Enter task description: ").strip()
            try:
                task_id = app.add_task(description)
                print(f"Task added with ID: {task_id}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            # View Tasks
            if app.is_empty():
                print("No tasks in the list")
            else:
                print("Tasks:")
                print("ID  | Status      | Description")
                print("----|-------------|--------------------")
                for task in sorted(app.get_all_tasks(), key=lambda t: t.id):
                    print(task)

        elif choice == "3":
            # Update Task
            task_id_str = input("Enter task ID to update: ").strip()
            try:
                task_id = validate_task_id(task_id_str)
                new_description = input("Enter new description: ").strip()
                app.update_task(task_id, new_description)
                print(f"Task {task_id} updated successfully")
            except (ValueError, KeyError) as e:
                print(f"Error: {e}")

        elif choice == "4":
            # Delete Task
            task_id_str = input("Enter task ID to delete: ").strip()
            try:
                task_id = validate_task_id(task_id_str)
                app.delete_task(task_id)
                print(f"Task {task_id} deleted successfully")
            except (ValueError, KeyError) as e:
                print(f"Error: {e}")

        elif choice == "5":
            # Mark Task Complete
            task_id_str = input("Enter task ID to mark complete: ").strip()
            try:
                task_id = validate_task_id(task_id_str)
                app.mark_task_complete(task_id)
                print(f"Task {task_id} marked as complete")
            except (ValueError, KeyError) as e:
                print(f"Error: {e}")

        elif choice == "6":
            # Mark Task Incomplete
            task_id_str = input("Enter task ID to mark incomplete: ").strip()
            try:
                task_id = validate_task_id(task_id_str)
                app.mark_task_incomplete(task_id)
                print(f"Task {task_id} marked as incomplete")
            except (ValueError, KeyError) as e:
                print(f"Error: {e}")

        elif choice == "7":
            # Exit
            print("Thank you for using the Todo List Application!")
            break

        else:
            print("Error: Invalid choice. Please enter a number between 1 and 7.")

        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()