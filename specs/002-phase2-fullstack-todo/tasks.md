---

description: "Task list template for feature implementation"
---

# Tasks: Phase II Full-Stack Todo Application

**Input**: Design documents from `/specs/002-phase2-fullstack-todo/`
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

- [X] T001 Create backend project structure per implementation plan in backend/
- [X] T002 Create frontend project structure per implementation plan in frontend/
- [X] T003 [P] Initialize backend with FastAPI dependencies in backend/requirements.txt
- [X] T004 [P] Initialize frontend with Next.js dependencies in frontend/package.json
- [ ] T005 [P] Configure linting and formatting tools for backend (pylint, black, mypy)
- [ ] T006 [P] Configure linting and formatting tools for frontend (ESLint, Prettier)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T007 Set up database schema and migrations framework in backend/
- [X] T008 [P] Implement authentication/authorization framework using Better Auth in backend/src/auth/
- [X] T009 [P] Setup API routing and middleware structure in backend/src/api/
- [X] T010 Create User and Todo models in backend/src/models/ based on data-model.md
- [X] T011 Create base services for user and todo operations in backend/src/services/
- [X] T012 Configure error handling and logging infrastructure in backend/src/utils/
- [X] T013 Setup environment configuration management in backend/.env
- [X] T014 [P] Create frontend authentication context/hook in frontend/src/hooks/
- [X] T015 [P] Create frontend API service for backend communication in frontend/src/services/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration (Priority: P1) 🎯 MVP

**Goal**: Enable new users to create an account in the system using the signup page

**Independent Test**: A new user can navigate to the signup page, enter their credentials, and successfully create an account that persists in the system.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US1] Contract test for /auth/register endpoint in backend/tests/contract/test_auth.py
- [ ] T017 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_registration.py

### Implementation for User Story 1

- [X] T018 [P] [US1] Create User model in backend/src/models/user.py based on data-model.md
- [X] T019 [P] [US1] Create UserCreate and UserResponse schemas in backend/src/models/schemas.py
- [X] T020 [US1] Implement user registration service in backend/src/services/user_service.py
- [X] T021 [US1] Implement /auth/register endpoint in backend/src/api/auth.py
- [X] T022 [US1] Add validation and error handling for registration in backend/src/api/auth.py
- [X] T023 [US1] Create signup page component in frontend/src/pages/signup.jsx
- [X] T024 [US1] Implement signup form with validation in frontend/src/components/SignupForm.jsx
- [X] T025 [US1] Connect signup form to backend API in frontend/src/services/authService.js

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Authentication (Priority: P2)

**Goal**: Allow registered users to securely sign in to access their todo list

**Independent Test**: A registered user can navigate to the sign-in page, enter their credentials, and gain access to their todo list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US2] Contract test for /auth/login endpoint in backend/tests/contract/test_auth.py
- [ ] T027 [P] [US2] Integration test for user login flow in backend/tests/integration/test_login.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Create login service in backend/src/services/auth_service.py
- [X] T029 [US2] Implement /auth/login endpoint in backend/src/api/auth.py
- [X] T030 [US2] Implement authentication middleware for protected routes in backend/src/middleware/auth.py
- [X] T031 [US2] Create login page component in frontend/src/pages/login.jsx
- [X] T032 [US2] Implement login form with validation in frontend/src/components/LoginForm.jsx
- [X] T033 [US2] Implement auth state management in frontend/src/context/AuthContext.jsx
- [X] T034 [US2] Connect login form to backend API in frontend/src/services/authService.js

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Todo Management (Priority: P3)

**Goal**: Allow authenticated users to create, view, update, and delete their personal todo items

**Independent Test**: An authenticated user can perform all basic todo operations (create, read, update, delete) on their own todos.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T035 [P] [US3] Contract test for /api/todos endpoints in backend/tests/contract/test_todos.py
- [ ] T036 [P] [US3] Integration test for todo management flow in backend/tests/integration/test_todos.py

### Implementation for User Story 3

- [X] T037 [P] [US3] Create Todo model in backend/src/models/todo.py based on data-model.md
- [X] T038 [P] [US3] Create TodoCreate, TodoUpdate, and TodoResponse schemas in backend/src/models/schemas.py
- [X] T039 [US3] Implement todo service with CRUD operations in backend/src/services/todo_service.py
- [X] T040 [US3] Implement /api/todos GET endpoint in backend/src/api/todos.py
- [X] T041 [US3] Implement /api/todos POST endpoint in backend/src/api/todos.py
- [X] T042 [US3] Implement /api/todos/{id} PUT endpoint in backend/src/api/todos.py
- [X] T043 [US3] Implement /api/todos/{id} DELETE endpoint in backend/src/api/todos.py
- [X] T044 [US3] Implement /api/todos/{id}/toggle-complete PATCH endpoint in backend/src/api/todos.py
- [X] T045 [US3] Enforce user-scoped data access in backend/src/services/todo_service.py
- [X] T046 [US3] Create todo list page in frontend/src/pages/todos.jsx
- [X] T047 [US3] Create todo form component in frontend/src/components/TodoForm.jsx
- [X] T048 [US3] Create todo item component in frontend/src/components/TodoItem.jsx
- [X] T049 [US3] Implement todo API service in frontend/src/services/todoService.js
- [X] T050 [US3] Connect todo components to backend API in frontend/src/pages/todos.jsx

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Todo Organization (Priority: P4)

**Goal**: Allow authenticated users to organize their todos by viewing, filtering, and managing them effectively

**Independent Test**: An authenticated user can view all their todos in an organized manner and perform bulk operations if needed.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T051 [P] [US4] Contract test for filtered todo endpoints in backend/tests/contract/test_todos.py
- [ ] T052 [P] [US4] Integration test for todo organization features in backend/tests/integration/test_todo_organization.py

### Implementation for User Story 4

- [X] T053 [P] [US4] Enhance todo service with filtering capabilities in backend/src/services/todo_service.py
- [X] T054 [US4] Implement query parameters for todo filtering in backend/src/api/todos.py
- [X] T055 [US4] Create todo filter component in frontend/src/components/TodoFilter.jsx
- [X] T056 [US4] Implement sorting and filtering in frontend/src/pages/todos.jsx
- [X] T057 [US4] Add bulk operations UI in frontend/src/components/BulkTodoOperations.jsx

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Secure Session Management (Priority: P5)

**Goal**: Allow authenticated users to maintain secure sessions and properly log out

**Independent Test**: An authenticated user can maintain their session across page navigations and securely log out when finished.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T058 [P] [US5] Contract test for session management endpoints in backend/tests/contract/test_session.py
- [ ] T059 [P] [US5] Integration test for session management flow in backend/tests/integration/test_session.py

### Implementation for User Story 5

- [ ] T060 [P] [US5] Implement logout endpoint in backend/src/api/auth.py
- [ ] T061 [US5] Implement session expiration handling in backend/src/auth/
- [X] T062 [US5] Create logout button/component in frontend/src/components/LogoutButton.jsx
- [X] T063 [US5] Implement session management in frontend/src/context/AuthContext.jsx
- [X] T064 [US5] Add session timeout handling in frontend/src/hooks/useSessionTimeout.js

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T065 [P] Documentation updates in docs/
- [ ] T066 Code cleanup and refactoring
- [ ] T067 Performance optimization across all stories
- [ ] T068 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [ ] T069 Security hardening
- [ ] T070 Run quickstart.md validation
- [X] T071 Implement responsive layout for mobile in frontend/src/components/Layout.jsx
- [X] T072 Handle error and empty states in frontend/src/components/ErrorBoundary.jsx and frontend/src/components/EmptyState.jsx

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
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Builds on US3 functionality
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Integrates with authentication flow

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
Task: "Contract test for /auth/register endpoint in backend/tests/contract/test_auth.py"
Task: "Integration test for user registration flow in backend/tests/integration/test_registration.py"

# Launch all models for User Story 1 together:
Task: "Create User model in backend/src/models/user.py based on data-model.md"
Task: "Create UserCreate and UserResponse schemas in backend/src/models/schemas.py"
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