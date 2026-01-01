# Quickstart Guide: Phase I Todo CLI Application

**Feature**: Phase I Todo CLI Application
**Date**: 2025-12-29
**Version**: Phase I

## Getting Started

### Prerequisites
- Python 3.8 or higher installed on your system

### Running the Application

1. **Navigate to the source directory**
   ```bash
   cd src/
   ```

2. **Run the application**
   ```bash
   python todo_app.py
   ```

3. **Follow the on-screen menu prompts**
   - The application will display a numbered menu
   - Enter the number corresponding to your desired action
   - Follow the prompts for each operation

### Basic Usage

#### Adding a Task
1. Select option `1` from the main menu
2. Enter your task description when prompted
3. The system will assign a unique ID and add the task

#### Viewing Tasks
1. Select option `2` from the main menu
2. All tasks will be displayed with their ID, status, and description

#### Updating a Task
1. Select option `3` from the main menu
2. Enter the ID of the task you want to update
3. Enter the new description when prompted

#### Deleting a Task
1. Select option `4` from the main menu
2. Enter the ID of the task you want to delete

#### Marking Tasks Complete/Incomplete
1. Select option `5` (Complete) or `6` (Incomplete) from the main menu
2. Enter the ID of the task you want to update

#### Exiting the Application
- Select option `7` from the main menu to exit

### Example Workflow
```
Todo List Application
=====================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7): 1
Enter task description: Buy groceries
Task added with ID: 1

Enter your choice (1-7): 2
Tasks:
ID  | Status      | Description
----|-------------|--------------------
1   | Incomplete  | Buy groceries

Enter your choice (1-7): 5
Enter task ID to mark complete: 1
Task 1 marked as complete

Enter your choice (1-7): 2
Tasks:
ID  | Status    | Description
----|-----------|--------------------
1   | Complete  | Buy groceries

Enter your choice (1-7): 7
```

### Error Handling
- If you enter an invalid menu choice, you'll see an error message and return to the main menu
- If you enter an invalid task ID, you'll receive an error message
- Empty task descriptions will be rejected

### Limitations
- Data is stored only in memory and will be lost when the application exits
- No file or database persistence
- Single-user application only