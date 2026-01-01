# Data Model: Phase I Todo CLI Application

**Feature**: Phase I Todo CLI Application
**Date**: 2025-12-29
**Modeler**: Claude

## Task Entity

### Structure
```python
class Task:
    id: int          # Unique identifier, auto-generated
    description: str # Text description of the task
    completed: bool  # Completion status (True = complete, False = incomplete)
```

### Fields and Constraints
- **id**:
  - Type: Integer
  - Unique: Yes (auto-incrementing from 1)
  - Required: Yes (automatically assigned)
  - Validation: Positive integer only

- **description**:
  - Type: String
  - Required: Yes (cannot be empty)
  - Validation: Must contain at least one non-whitespace character
  - Max length: 500 characters (to prevent extremely long descriptions)

- **completed**:
  - Type: Boolean
  - Required: Yes (defaults to False when creating new tasks)
  - Values: True (complete) or False (incomplete)

### State Transitions
- New Task: `completed = False` (default)
- Mark Complete: `completed = True`
- Mark Incomplete: `completed = False`

### Validation Rules
1. Task descriptions must not be empty or contain only whitespace
2. Task IDs must be positive integers
3. Operations on non-existent tasks must result in appropriate error handling
4. Task updates must preserve the ID

### In-Memory Storage Structure
```python
# List of Task objects
tasks: List[Task] = []

# For efficient lookups by ID
task_index: Dict[int, Task] = {}
```

### Operations
- Create: Add new Task object to the list with auto-generated ID
- Read: Retrieve Task object by ID
- Update: Modify Task description by ID
- Delete: Remove Task object by ID
- Mark Complete/Incomplete: Update Task status by ID