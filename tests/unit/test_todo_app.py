# Simple test to verify the todo application functionality
import sys
import os

# Add the src directory to the path so we can import todo_app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src'))

from todo_app import TodoApp, Task

def test_todo_app():
    """Test the basic functionality of the TodoApp."""
    print("Testing Todo Application...")

    # Create a new app instance
    app = TodoApp()

    # Test 1: Add a task
    task_id = app.add_task("Test task description")
    print(f"PASS: Added task with ID: {task_id}")

    # Test 2: Verify task was added
    tasks = app.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == task_id
    assert tasks[0].description == "Test task description"
    print("PASS: Task added correctly")

    # Test 3: Get specific task
    task = app.get_task(task_id)
    assert task.id == task_id
    assert task.description == "Test task description"
    assert task.completed == False
    print("PASS: Task retrieval works correctly")

    # Test 4: Update task
    app.update_task(task_id, "Updated task description")
    updated_task = app.get_task(task_id)
    assert updated_task.description == "Updated task description"
    print("PASS: Task update works correctly")

    # Test 5: Mark task complete
    app.mark_task_complete(task_id)
    completed_task = app.get_task(task_id)
    assert completed_task.completed == True
    print("PASS: Mark task complete works correctly")

    # Test 6: Mark task incomplete
    app.mark_task_incomplete(task_id)
    incomplete_task = app.get_task(task_id)
    assert incomplete_task.completed == False
    print("PASS: Mark task incomplete works correctly")

    # Test 7: Delete task
    app.delete_task(task_id)
    assert app.is_empty() == True
    print("PASS: Task deletion works correctly")

    # Test 8: Error handling - invalid task ID
    try:
        app.get_task(999)
        assert False, "Should have raised KeyError"
    except KeyError:
        print("PASS: Error handling for invalid task ID works correctly")

    # Test 9: Error handling - empty description
    try:
        app.add_task("")
        assert False, "Should have raised ValueError"
    except ValueError:
        print("PASS: Error handling for empty description works correctly")

    print("\nAll tests passed!")
    print("The Todo Application is working correctly.")

if __name__ == "__main__":
    test_todo_app()