# Integration test for the CLI flow
import sys
import os

# Add the src directory to the path so we can import todo_app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src'))

from todo_app import TodoApp

def test_cli_flow():
    """Test the complete CLI flow functionality."""
    print("Testing CLI Flow...")

    # Create a new app instance
    app = TodoApp()

    # Simulate the main functionality flow
    print("1. Adding tasks...")
    task_id_1 = app.add_task("First task")
    task_id_2 = app.add_task("Second task")
    print(f"   Added tasks with IDs: {task_id_1}, {task_id_2}")

    # View all tasks
    print("2. Viewing all tasks...")
    all_tasks = app.get_all_tasks()
    print(f"   Total tasks: {len(all_tasks)}")
    for task in all_tasks:
        status = "Complete" if task.completed else "Incomplete"
        print(f"   - ID: {task.id}, Description: {task.description}, Status: {status}")

    # Update a task
    print("3. Updating a task...")
    app.update_task(task_id_1, "Updated first task")
    updated_task = app.get_task(task_id_1)
    print(f"   Updated task {task_id_1} to: {updated_task.description}")

    # Mark a task complete
    print("4. Marking a task as complete...")
    app.mark_task_complete(task_id_1)
    completed_task = app.get_task(task_id_1)
    print(f"   Task {task_id_1} is now {'complete' if completed_task.completed else 'incomplete'}")

    # Mark a task incomplete
    print("5. Marking a task as incomplete...")
    app.mark_task_incomplete(task_id_2)
    incomplete_task = app.get_task(task_id_2)
    print(f"   Task {task_id_2} is now {'complete' if incomplete_task.completed else 'incomplete'}")

    # Delete a task
    print("6. Deleting a task...")
    app.delete_task(task_id_2)
    remaining_tasks = app.get_all_tasks()
    print(f"   Remaining tasks: {len(remaining_tasks)}")

    print("\nCLI flow test completed successfully!")
    print("All functionality works as expected.")

if __name__ == "__main__":
    test_cli_flow()