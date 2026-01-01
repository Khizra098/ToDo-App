---
description: "Task list template for feature implementation"
---

# Tasks: Phase II Full-Stack Web Todo Application

**Constitutional Compliance**: All tasks must follow Evolution of Todo Constitution principles
- Spec-Driven Development: Tasks derived from approved specifications and plans
- Agent Behavior: No feature invention beyond approved specifications
- Phase Governance: Tasks aligned with current phase requirements (Phase II: web app with Neon/Next.js)
- Technology Constraints: Implementation uses approved technology stack per phase (Phase I: console only, Phase II: web app with Neon/Next.js, Phase III+: advanced infrastructure)
- Quality Principles: Tasks ensure clean architecture and separation of concerns

**Input**: Design documents from `/specs/002-web-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Full-stack project**: `backend/` and `frontend/` directories
- **Backend**: `backend/src/`, `backend/tests/`
- **Frontend**: `frontend/src/`, `frontend/tests/`
- Paths shown below follow this structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 [P] Create backend/ directory structure per plan.md
- [x] T002 [P] Create frontend/ directory structure per plan.md
- [x] T003 [P] Initialize backend requirements.txt with FastAPI, SQLModel, Neon dependencies
- [x] T004 [P] Initialize frontend package.json with Next.js dependencies
- [x] T005 Create initial gitignore files for both backend and frontend

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Foundational tasks for the web application:

- [x] T006 Set up Neon PostgreSQL connection in backend per data-model.md
- [x] T007 [P] Create User data model in backend/src/models/user.py per data-model.md
- [x] T008 [P] Create Todo data model in backend/src/models/todo.py per data-model.md
- [x] T009 [P] Set up Better Auth integration in backend per plan.md
- [x] T010 Create authentication middleware for protected routes per plan.md
- [x] T011 Initialize Next.js application in frontend per plan.md
- [x] T012 Set up API communication layer in frontend/src/services/api.ts per contracts/api-contracts.md

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: Backend - User Authentication (Priority: P1)

**Goal**: Enable user signup and signin functionality with proper authentication

**Independent Test**: Can be fully tested by registering a new user and authenticating successfully.

### Tests for User Authentication (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T013 [P] [US6] Unit test for user signup functionality in backend/tests/unit/test_auth.py
- [ ] T014 [P] [US6] Unit test for user signin functionality in backend/tests/unit/test_auth.py

### Implementation for User Authentication

- [x] T015 [P] [US6] Implement signup endpoint in backend/src/api/auth.py per contracts/api-contracts.md
- [x] T016 [P] [US6] Implement signin endpoint in backend/src/api/auth.py per contracts/api-contracts.md
- [x] T017 [US6] Implement signout endpoint in backend/src/api/auth.py per contracts/api-contracts.md
- [x] T018 [US6] Add input validation for auth endpoints per spec.md FR-008

**Checkpoint**: At this point, User Story 6 should be fully functional and testable independently

---

## Phase 4: Backend - Todo CRUD Operations (Priority: P1)

**Goal**: Provide RESTful API endpoints for todo management with user-scoped access

**Independent Test**: Can be fully tested by creating, retrieving, updating, and deleting todos through the API.

### Tests for Todo CRUD Operations (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US1] Unit test for todo creation in backend/tests/unit/test_todos.py
- [ ] T020 [P] [US2] Unit test for todo retrieval in backend/tests/unit/test_todos.py

### Implementation for Todo CRUD Operations

- [x] T021 [P] [US1] Implement todo creation endpoint in backend/src/api/todos.py per contracts/api-contracts.md
- [x] T022 [P] [US2] Implement todo retrieval endpoint in backend/src/api/todos.py per contracts/api-contracts.md
- [x] T023 [US3] Implement todo update endpoint in backend/src/api/todos.py per contracts/api-contracts.md
- [x] T024 [US4] Implement todo deletion endpoint in backend/src/api/todos.py per contracts/api-contracts.md
- [x] T025 [US5] Implement todo completion toggle endpoint in backend/src/api/todos.py per contracts/api-contracts.md
- [x] T026 [US1-US5] Implement user-scoped data access enforcement per spec.md FR-007
- [x] T027 [US1-US5] Add backend error handling per plan.md

**Checkpoint**: At this point, User Stories 1-5 should both work independently

---

## Phase 5: Frontend - Authentication Pages (Priority: P1)

**Goal**: Create signup and signin pages with proper authentication flow

**Independent Test**: Can be fully tested by navigating to auth pages and attempting signup/signin.

### Tests for Authentication Pages (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US11] Unit test for signup page component in frontend/tests/unit/test_auth_pages.js
- [ ] T029 [P] [US11] Unit test for signin page component in frontend/tests/unit/test_auth_pages.js

### Implementation for Authentication Pages

- [x] T030 [P] [US11] Create signup page component in frontend/src/pages/auth/signup.tsx per plan.md
- [x] T031 [P] [US11] Create signin page component in frontend/src/pages/auth/signin.tsx per plan.md
- [x] T032 [US12] Implement auth state handling in frontend/src/hooks/useAuth.ts per plan.md
- [x] T033 [US11] Add form validation to auth pages per spec.md FR-014

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Frontend - Todo Management UI (Priority: P1)

**Goal**: Create pages and components for todo list management

**Independent Test**: Can be fully tested by navigating to todo pages and performing management operations.

### Tests for Todo Management UI (OPTIONAL - only if tests requested) ⚠️

- [ ] T034 [P] [US8] Unit test for todo list component in frontend/tests/unit/test_todo_components.js
- [ ] T035 [P] [US9] Unit test for add todo form component in frontend/tests/unit/test_todo_components.js

### Implementation for Todo Management UI

- [x] T036 [P] [US8] Create todo list page in frontend/src/pages/todos/index.tsx per plan.md
- [x] T037 [P] [US8] Create TodoList component in frontend/src/components/TodoList.tsx per plan.md
- [x] T038 [P] [US9] Create add todo page in frontend/src/pages/todos/create.tsx per plan.md
- [x] T039 [P] [US9] Create TodoForm component in frontend/src/components/TodoForm.tsx per plan.md
- [x] T040 [US10] Create edit todo page in frontend/src/pages/todos/edit/[id].tsx per plan.md
- [x] T041 [US11] Create delete todo functionality in frontend/src/components/TodoList.tsx per plan.md
- [x] T042 [US12] Create toggle todo completion component in frontend/src/components/TodoList.tsx per plan.md

---

## Phase 7: Frontend - Responsive UI and Error Handling (Priority: P2)

**Goal**: Implement responsive layout and proper error/empty states

**Independent Test**: Can be fully tested by accessing the UI on different screen sizes and testing error scenarios.

### Tests for Responsive UI and Error Handling (OPTIONAL - only if tests requested) ⚠️

- [ ] T043 [P] [US18] Unit test for responsive layout in frontend/tests/unit/test_responsive.js
- [ ] T044 [P] [US19] Unit test for error state handling in frontend/tests/unit/test_error_handling.js

### Implementation for Responsive UI and Error Handling

- [x] T045 [P] [US18] Implement responsive layout in frontend/src/styles/globals.css per plan.md
- [x] T046 [P] [US18] Add responsive design to all components per plan.md
- [x] T047 [US19] Implement error state handling in frontend/src/components/TodoList.tsx per spec.md FR-015
- [x] T048 [US19] Implement empty state handling in frontend/src/components/TodoList.tsx per spec.md FR-015

---

## Phase 8: Integration & Cross-Cutting Concerns

**Purpose**: Integration of frontend and backend systems

- [x] T049 [P] Integrate frontend with backend API per contracts/api-contracts.md
- [x] T050 [P] Complete auth flow integration between frontend and backend per contracts/api-contracts.md
- [x] T051 [P] Set up local development configuration per quickstart.md
- [x] T052 [P] Add environment configuration for both frontend and backend
- [ ] T053 [P] Create comprehensive integration tests in backend/tests/integration/
- [ ] T054 [P] Create comprehensive integration tests in frontend/tests/integration/
- [x] T055 Run quickstart.md validation to ensure application works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Integration (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 6 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 1-5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US6 but should be independently testable
- **User Story 11 (P1)**: Can start after Foundational (Phase 2) - May integrate with US6 but should be independently testable
- **User Story 8-12 (P1)**: Can start after Foundational (Phase 2) - May integrate with US6/US11 but should be independently testable
- **User Story 18-19 (P2)**: Can start after Foundational (Phase 2) - May integrate with US8-12 but should be independently testable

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

### MVP First (User Stories 6, 1, 2, 8, 11 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 6 (Authentication)
4. Complete Phase 4: User Stories 1 & 2 (Todo Creation/Retrieval)
5. Complete Phase 5: User Story 11 (Auth Pages)
6. Complete Phase 6: User Stories 8 (Todo List Page)
7. **STOP and VALIDATE**: Test core functionality independently
8. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 6 → Test independently → Deploy/Demo (Authentication!)
3. Add User Stories 1 & 2 → Test independently → Deploy/Demo (Todo CRUD!)
4. Add User Story 11 → Test independently → Deploy/Demo (Auth UI!)
5. Add User Story 8 → Test independently → Deploy/Demo (Todo UI!)
6. Add User Story 3-5 → Test independently → Deploy/Demo (Full Todo Management!)
7. Add User Stories 9-12 → Test independently → Deploy/Demo (Edit/Delete/Toggle!)
8. Add User Stories 18-19 → Test independently → Deploy/Demo (Responsive + Error Handling!)
9. Add Integration → Test end-to-end → Deploy/Demo (Complete App!)
10. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 6 (Backend Auth)
   - Developer B: User Stories 1-5 (Backend CRUD)
   - Developer C: User Story 11 (Frontend Auth)
   - Developer D: User Stories 8-12 (Frontend Todo UI)
   - Developer E: User Stories 18-19 (Frontend Polish)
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