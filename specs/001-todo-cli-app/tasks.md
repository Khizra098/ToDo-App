---
description: "Task list template for feature implementation"
---

# Tasks: Phase I Todo CLI Application

**Constitutional Compliance**: All tasks must follow Evolution of Todo Constitution principles
- Spec-Driven Development: Tasks derived from approved specifications and plans
- Agent Behavior: No feature invention beyond approved specifications
- Phase Governance: Tasks aligned with current phase requirements
- Technology Constraints: Implementation uses approved technology stack
- Quality Principles: Tasks ensure clean architecture and separation of concerns

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Create src/ directory and initialize todo_app.py file
- [x] T003 [P] Create tests/ directory with unit/ and integration/ subdirectories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Foundational tasks for the todo application:

- [x] T004 Define Task class in src/todo_app.py based on data-model.md
- [x] T005 [P] Implement in-memory task storage (list/dict) in src/todo_app.py
- [x] T006 [P] Implement unique ID generation mechanism in src/todo_app.py
- [x] T007 Create application main loop structure in src/todo_app.py
- [x] T008 Implement basic menu display function in src/todo_app.py
- [x] T009 Create input validation helper functions in src/todo_app.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks to the todo list with a description

**Independent Test**: Can be fully tested by launching the application, selecting the add task option, entering task details, and verifying the task appears in the list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Task creation in tests/unit/test_todo_app.py
- [x] T011 [P] [US1] Unit test for add_task function in tests/unit/test_todo_app.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Create Task class with id, description, completed fields per data-model.md
- [x] T013 [US1] Implement add_task function in src/todo_app.py
- [x] T014 [US1] Implement add task menu option in main loop per contracts/cli-contracts.md
- [x] T015 [US1] Add input validation for empty task descriptions per spec.md FR-001
- [x] T016 [US1] Add error handling for empty descriptions per spec.md FR-008

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to view their complete list of tasks with ID, description, and completion status

**Independent Test**: Can be fully tested by adding some tasks and then viewing the complete list to confirm all tasks are displayed with their status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T017 [P] [US2] Unit test for view_tasks function in tests/unit/test_todo_app.py
- [x] T018 [P] [US2] Integration test for viewing empty task list in tests/integration/test_cli_flow.py

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement view_tasks function in src/todo_app.py
- [x] T020 [US2] Implement view task menu option in main loop per contracts/cli-contracts.md
- [x] T021 [US2] Add formatted display for tasks per spec.md FR-002
- [x] T022 [US2] Add handling for empty task list per spec.md FR-010

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Allow users to update the description of existing tasks

**Independent Test**: Can be fully tested by adding a task, updating its description, and verifying the change is reflected in the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T023 [P] [US3] Unit test for update_task function in tests/unit/test_todo_app.py

### Implementation for User Story 3

- [x] T024 [P] [US3] Implement update_task function in src/todo_app.py
- [x] T025 [US3] Implement update task menu option in main loop per contracts/cli-contracts.md
- [x] T026 [US3] Add input validation for task ID and description per spec.md FR-003
- [x] T027 [US3] Add error handling for invalid task IDs per spec.md FR-007 and FR-008

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to delete tasks from their list

**Independent Test**: Can be fully tested by adding tasks, deleting one, and verifying it no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T028 [P] [US4] Unit test for delete_task function in tests/unit/test_todo_app.py

### Implementation for User Story 4

- [x] T029 [P] [US4] Implement delete_task function in src/todo_app.py
- [x] T030 [US4] Implement delete task menu option in main loop per contracts/cli-contracts.md
- [x] T031 [US4] Add validation for task ID per spec.md FR-004
- [x] T032 [US4] Add error handling for invalid task IDs per spec.md FR-007 and FR-008

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Allow users to mark tasks as complete or incomplete

**Independent Test**: Can be fully tested by adding tasks, marking them as complete/incomplete, and verifying the status changes are reflected in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T033 [P] [US5] Unit test for mark_task_complete function in tests/unit/test_todo_app.py
- [x] T034 [P] [US5] Unit test for mark_task_incomplete function in tests/unit/test_todo_app.py

### Implementation for User Story 5

- [x] T035 [P] [US5] Implement mark_task_complete function in src/todo_app.py
- [x] T036 [P] [US5] Implement mark_task_incomplete function in src/todo_app.py
- [x] T037 [US5] Implement mark complete menu option in main loop per contracts/cli-contracts.md
- [x] T038 [US5] Implement mark incomplete menu option in main loop per contracts/cli-contracts.md
- [x] T039 [US5] Add validation for task ID per spec.md FR-005
- [x] T040 [US5] Add error handling for invalid task IDs per spec.md FR-007 and FR-008

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T041 [P] Add comprehensive error handling for all user inputs per spec.md FR-008
- [x] T042 [P] Add input validation for menu choices per contracts/cli-contracts.md
- [x] T043 [P] Implement graceful exit functionality per contracts/cli-contracts.md
- [x] T044 [P] Add application startup and welcome message
- [x] T045 [P] Add documentation comments to all functions
- [x] T046 [P] Create comprehensive unit tests for all functionality in tests/unit/test_todo_app.py
- [x] T047 [P] Create integration tests for CLI flow in tests/integration/test_cli_flow.py
- [x] T048 Run quickstart.md validation to ensure application works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Stories 1, 2, and 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Task List)
5. Complete Phase 7: User Story 5 (Mark Complete/Incomplete)
6. **STOP and VALIDATE**: Test core functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Add Task!)
3. Add User Story 2 → Test independently → Deploy/Demo (View Tasks!)
4. Add User Story 5 → Test independently → Deploy/Demo (Mark Complete/Incomplete!)
5. Add User Story 3 → Test independently → Deploy/Demo (Update Tasks!)
6. Add User Story 4 → Test independently → Deploy/Demo (Delete Tasks!)
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Stories 3 & 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence