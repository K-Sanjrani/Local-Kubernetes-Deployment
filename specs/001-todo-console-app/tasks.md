---

description: "Task list template for feature implementation"
---

# Tasks: Phase I - Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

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

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/todo_app/
- [X] T002 Initialize Python project with __init__.py files in src/todo_app/, src/todo_app/models/, src/todo_app/services/, src/todo_app/cli/
- [X] T003 [P] Configure pytest testing framework with test directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create Task data model and in-memory storage in src/todo_app/models/task.py
- [X] T005 [P] Implement TaskService with in-memory storage in src/todo_app/services/task_service.py
- [X] T006 [P] Create custom exceptions for error handling in src/todo_app/exceptions.py
- [X] T007 Create base models/entities that all stories depend on
- [X] T008 Configure error handling and validation logic
- [X] T009 Setup ID generation counter in src/todo_app/services/task_service.py
- [X] T010 Implement CLI menu and application loop in src/todo_app/cli/main.py
- [X] T011 Setup application startup and exit flow in src/todo_app/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list

**Independent Test**: Can successfully add a new task to the list and verify it appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Unit test for adding task with valid description in tests/unit/test_services/test_task_service.py
- [ ] T013 [P] [US1] Unit test for adding task to empty list in tests/unit/test_services/test_task_service.py
- [ ] T014 [P] [US1] Unit test for validation of empty descriptions in tests/unit/test_services/test_task_service.py

### Implementation for User Story 1

- [ ] T015 [P] [US1] Create Task model with ID, description, status in src/todo_app/models/task.py
- [ ] T016 [P] [US1] Implement TaskService.add_task method in src/todo_app/services/task_service.py
- [ ] T017 [US1] Implement add_task functionality in CLI interface in src/todo_app/cli/main.py
- [ ] T018 [US1] Add validation for empty descriptions in src/todo_app/services/task_service.py
- [ ] T019 [US1] Add CLI input validation for empty descriptions in src/todo_app/cli/main.py
- [ ] T020 [US1] Add error handling for add task in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to view all their tasks with IDs and completion status

**Independent Test**: Can display the list of all tasks with their IDs, descriptions, and completion status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T021 [P] [US2] Unit test for viewing empty task list in tests/unit/test_services/test_task_service.py
- [ ] T022 [P] [US2] Unit test for viewing task list with multiple items in tests/unit/test_services/test_task_service.py

### Implementation for User Story 2

- [ ] T023 [P] [US2] Implement TaskService.get_all_tasks method in src/todo_app/services/task_service.py
- [ ] T024 [US2] Implement view_task_list functionality in CLI interface in src/todo_app/cli/main.py
- [ ] T025 [US2] Add formatting for task display in src/todo_app/cli/main.py
- [ ] T026 [US2] Handle empty task list case in src/todo_app/cli/main.py
- [ ] T027 [US2] Add error handling for view task list in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Description (Priority: P2)

**Goal**: Allow users to update the description of existing tasks

**Independent Test**: Can update the description of an existing task and verify the change is reflected in the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US3] Unit test for updating task description with valid input in tests/unit/test_services/test_task_service.py
- [ ] T029 [P] [US3] Unit test for updating task with invalid ID in tests/unit/test_services/test_task_service.py
- [ ] T030 [P] [US3] Unit test for validation of empty descriptions in update task in tests/unit/test_services/test_task_service.py

### Implementation for User Story 3

- [ ] T031 [P] [US3] Implement TaskService.update_task method in src/todo_app/services/task_service.py
- [ ] T032 [US3] Implement update_task functionality in CLI interface in src/todo_app/cli/main.py
- [ ] T033 [US3] Add validation for empty descriptions in update_task in src/todo_app/services/task_service.py
- [ ] T034 [US3] Add ID validation for update_task in src/todo_app/services/task_service.py
- [ ] T035 [US3] Add error handling for update task in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to delete tasks by ID

**Independent Test**: Can delete a specific task and verify it no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T036 [P] [US4] Unit test for deleting existing task in tests/unit/test_services/test_task_service.py
- [ ] T037 [P] [US4] Unit test for deleting task with invalid ID in tests/unit/test_services/test_task_service.py

### Implementation for User Story 4

- [ ] T038 [P] [US4] Implement TaskService.delete_task method in src/todo_app/services/task_service.py
- [ ] T039 [US4] Implement delete_task functionality in CLI interface in src/todo_app/cli/main.py
- [ ] T040 [US4] Add ID validation for delete_task in src/todo_app/services/task_service.py
- [ ] T041 [US4] Add error handling for delete task in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete / Incomplete (Priority: P2)

**Goal**: Allow users to mark tasks as complete or incomplete by ID

**Independent Test**: Can mark a task as complete or incomplete and verify the status change is reflected in the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T042 [P] [US5] Unit test for marking task as complete in tests/unit/test_services/test_task_service.py
- [ ] T043 [P] [US5] Unit test for marking task as incomplete in tests/unit/test_services/test_task_service.py
- [ ] T044 [P] [US5] Unit test for marking task with invalid ID in tests/unit/test_services/test_task_service.py

### Implementation for User Story 5

- [ ] T045 [P] [US5] Implement TaskService.mark_task_status method in src/todo_app/services/task_service.py
- [ ] T046 [US5] Implement mark_task_status functionality in CLI interface in src/todo_app/cli/main.py
- [ ] T047 [US5] Add ID validation for mark_task_status in src/todo_app/services/task_service.py
- [ ] T048 [US5] Add error handling for mark task status in src/todo_app/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T049 [P] Documentation updates in docs/
- [ ] T050 Code cleanup and refactoring
- [ ] T051 Performance optimization across all stories
- [ ] T052 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T053 Security hardening
- [ ] T054 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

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

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for adding task with valid description in tests/unit/test_services/test_task_service.py"
Task: "Unit test for adding task to empty list in tests/unit/test_services/test_task_service.py"
Task: "Unit test for validation of empty descriptions in tests/unit/test_services/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Create Task model with ID, description, status in src/todo_app/models/task.py"
Task: "Implement TaskService.add_task method in src/todo_app/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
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