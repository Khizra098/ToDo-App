# CLI Contracts: Phase I Todo CLI Application

**Feature**: Phase I Todo CLI Application
**Date**: 2025-12-29
**Contract**: CLI Interface Specification

## Overview
This document specifies the command-line interface contracts for the todo application, defining the user interaction patterns and expected behaviors for each operation.

## Main Menu Interface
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

Enter your choice (1-7):
```

## Operation Contracts

### 1. Add Task
**Input**: User enters task description after selection
**Flow**:
- User selects option 1
- System prompts: "Enter task description: "
- User enters description text
- System validates description (not empty/whitespace)
- System creates new task with auto-generated ID
- System responds: "Task added with ID: {id}"

**Success Response**: Task added successfully with unique ID
**Error Cases**:
- Empty description: "Error: Task description cannot be empty"
- Invalid input: "Error: Invalid input, please try again"

### 2. View Tasks
**Input**: No additional input required
**Flow**:
- User selects option 2
- System checks if task list is empty
- If empty: displays "No tasks in the list"
- If not empty: displays formatted list with ID, description, and status

**Success Response**:
```
Tasks:
ID  | Status    | Description
----|-----------|--------------------
1   | Incomplete| Buy groceries
2   | Complete  | Finish report
```

**Error Cases**:
- No tasks: "No tasks in the list"

### 3. Update Task
**Input**: User provides task ID and new description
**Flow**:
- User selects option 3
- System prompts: "Enter task ID to update: "
- User enters ID
- System prompts: "Enter new description: "
- User enters new description
- System validates ID exists and description is not empty
- System updates task description

**Success Response**: "Task {id} updated successfully"
**Error Cases**:
- Invalid ID: "Error: Task with ID {id} not found"
- Empty description: "Error: Task description cannot be empty"

### 4. Delete Task
**Input**: User provides task ID to delete
**Flow**:
- User selects option 4
- System prompts: "Enter task ID to delete: "
- User enters ID
- System validates ID exists
- System removes task from list

**Success Response**: "Task {id} deleted successfully"
**Error Cases**:
- Invalid ID: "Error: Task with ID {id} not found"

### 5. Mark Task Complete
**Input**: User provides task ID to mark complete
**Flow**:
- User selects option 5
- System prompts: "Enter task ID to mark complete: "
- User enters ID
- System validates ID exists
- System updates task status to complete

**Success Response**: "Task {id} marked as complete"
**Error Cases**:
- Invalid ID: "Error: Task with ID {id} not found"

### 6. Mark Task Incomplete
**Input**: User provides task ID to mark incomplete
**Flow**:
- User selects option 6
- System prompts: "Enter task ID to mark incomplete: "
- User enters ID
- System validates ID exists
- System updates task status to incomplete

**Success Response**: "Task {id} marked as incomplete"
**Error Cases**:
- Invalid ID: "Error: Task with ID {id} not found"

### 7. Exit
**Input**: No additional input required
**Flow**:
- User selects option 7
- System exits gracefully

**Success Response**: Application terminates

## Error Handling Contracts
- All error messages follow format: "Error: [descriptive message]"
- Invalid menu choices return to main menu with error message
- All operations validate inputs before making changes
- System maintains consistent state even after errors