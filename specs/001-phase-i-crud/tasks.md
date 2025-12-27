---
description: "Implementation tasks for Phase I - Simple CRUD Todo Console App"
---

# Tasks: Phase I - Simple CRUD Todo Console App

**Input**: Design documents from `specs/001-phase-i-crud/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md, research.md, quickstart.md

**Tests**: Not explicitly requested in specification - tasks focus on implementation only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)
- All paths relative to repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure per plan.md section "Project Structure"

- [ ] T001 Create project directory structure (src/, src/models/, src/services/, src/cli/, src/config/)
- [ ] T002 [P] Create __init__.py files in all Python packages (src/, src/models/, src/services/, src/cli/, src/config/)
- [ ] T003 [P] Create src/config/constants.py with configuration values (max description length=500, menu options, error messages per cli-interface.md)

**Checkpoint**: Project structure ready - user story implementation can now begin

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Task dataclass in src/models/task.py with fields (id: int, description: str, is_complete: bool=False, created_at: datetime) per data-model.md lines 19-37
- [ ] T005 Add __post_init__ validation to Task in src/models/task.py (ID > 0, description 1-500 chars non-empty, type checks) per data-model.md lines 39-60
- [ ] T006 [P] Add __str__ and __repr__ methods to Task in src/models/task.py for display formatting per data-model.md lines 62-69
- [ ] T007 Initialize TodoManager class in src/services/todo_manager.py with empty task list and next_id=1 counter per plan.md lines 90-94
- [ ] T008 [P] Create display_menu() function in src/cli/menu.py to show numbered menu options 1-7 per cli-interface.md lines 54-69
- [ ] T009 [P] Create display_error(message) function in src/cli/menu.py with ❌ prefix per cli-interface.md error format
- [ ] T010 [P] Create display_success(message) function in src/cli/menu.py with ✅ prefix per cli-interface.md success format
- [ ] T011 Create validate_menu_choice(input_str) function in src/cli/controller.py returning (valid: bool, choice: int, error_message: str) per plan.md lines 228-235
- [ ] T012 Create validate_task_id(input_str) function in src/cli/controller.py returning (valid: bool, task_id: int, error_message: str) per plan.md lines 237-242
- [ ] T013 Create validate_description(desc) function in src/cli/controller.py returning (valid: bool, error_message: str) per plan.md lines 244-250

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with auto-generated IDs and descriptions

**Independent Test**: Launch app, select option 1, enter "Buy groceries", view list to confirm task added with ID 1

**Spec Reference**: spec.md lines 10-24 (User Story 1 - Add New Tasks)
**Plan Reference**: plan.md lines 99-115 (Service Layer Contract - add_task method)
**Contract Reference**: cli-interface.md lines 124-170 (Add Task Flow)

### Implementation for User Story 1

- [ ] T014 [P] [US1] Implement add_task(description) method in src/services/todo_manager.py returning (success, message, Task) per plan.md lines 99-115
- [ ] T015 [P] [US1] Implement _find_task(task_id) helper method in src/services/todo_manager.py for ID lookup per plan.md lines 262-268
- [ ] T016 [US1] Implement handle_add_task() function in src/cli/controller.py (prompt for description, validate, call service, display result) per cli-interface.md lines 124-170
- [ ] T017 [US1] Integrate add_task option (1) into main application loop in src/main.py dispatching to handle_add_task()

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add tasks and receive unique IDs

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks with ID, description, and completion status

**Independent Test**: Add 3 tasks, select option 2, confirm all tasks displayed in table format with status

**Spec Reference**: spec.md lines 27-41 (User Story 2 - View All Tasks)
**Plan Reference**: plan.md lines 117-120 (Service Layer Contract - get_all_tasks method)
**Contract Reference**: cli-interface.md lines 172-226 (View Tasks Flow)

### Implementation for User Story 2

- [ ] T018 [P] [US2] Implement get_all_tasks() method in src/services/todo_manager.py returning (True, "", List[Task]) per plan.md lines 117-120
- [ ] T019 [P] [US2] Implement display_task_list(tasks) function in src/cli/menu.py with table format (ID | Status | Description) per cli-interface.md lines 178-204
- [ ] T020 [P] [US2] Implement display_empty_list() function in src/cli/menu.py with message "Your todo list is empty" per cli-interface.md lines 206-215
- [ ] T021 [US2] Implement handle_view_tasks() function in src/cli/controller.py (call service, format display, handle empty list) per cli-interface.md lines 172-226
- [ ] T022 [US2] Integrate view_tasks option (2) into main application loop in src/main.py dispatching to handle_view_tasks()

**Checkpoint**: At this point, User Stories 1 AND 2 work together - users can add tasks and view them (MVP COMPLETE)

---

## Phase 5: User Story 3 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status by ID

**Independent Test**: Add task, mark it complete (option 5), view to confirm ✓ symbol, mark incomplete (option 6), view to confirm change

**Spec Reference**: spec.md lines 44-58 (User Story 3 - Mark Tasks Complete or Incomplete)
**Plan Reference**: plan.md lines 133-142 (Service Layer Contract - mark_task_complete/incomplete methods)
**Contract Reference**: cli-interface.md lines 342-409 (Mark Complete/Incomplete Flows)

### Implementation for User Story 3

- [ ] T023 [P] [US3] Implement mark_task_complete(task_id) method in src/services/todo_manager.py returning (success, message, Task) per plan.md lines 133-136
- [ ] T024 [P] [US3] Implement mark_task_incomplete(task_id) method in src/services/todo_manager.py returning (success, message, Task) per plan.md lines 138-142
- [ ] T025 [US3] Implement handle_mark_complete() function in src/cli/controller.py (prompt ID, validate, call service, display result) per cli-interface.md lines 342-381
- [ ] T026 [US3] Implement handle_mark_incomplete() function in src/cli/controller.py (prompt ID, validate, call service, display result) per cli-interface.md lines 383-409
- [ ] T027 [US3] Integrate mark_complete option (5) and mark_incomplete option (6) into main application loop in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 work independently - core task management functional

---

## Phase 6: User Story 4 - Update Task Description (Priority: P3)

**Goal**: Enable users to modify task descriptions while preserving status

**Independent Test**: Add task "Buy milk", update to "Buy organic milk" (option 3), view to confirm description changed and status preserved

**Spec Reference**: spec.md lines 61-75 (User Story 4 - Update Task Description)
**Plan Reference**: plan.md lines 122-128 (Service Layer Contract - update_task method)
**Contract Reference**: cli-interface.md lines 228-281 (Update Task Flow)

### Implementation for User Story 4

- [ ] T028 [P] [US4] Implement update_task(task_id, new_description) method in src/services/todo_manager.py returning (success, message, Task) per plan.md lines 122-128
- [ ] T029 [US4] Implement handle_update_task() function in src/cli/controller.py (prompt ID and new description, validate both, call service, display result) per cli-interface.md lines 228-281
- [ ] T030 [US4] Integrate update_task option (3) into main application loop in src/main.py dispatching to handle_update_task()

**Checkpoint**: At this point, User Stories 1-4 work independently - users can add, view, mark, and update tasks

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks from the list by ID

**Independent Test**: Add 3 tasks, delete task ID 2 (option 4), view list to confirm only 2 tasks remain

**Spec Reference**: spec.md lines 78-92 (User Story 5 - Delete Tasks)
**Plan Reference**: plan.md lines 130-132 (Service Layer Contract - delete_task method)
**Contract Reference**: cli-interface.md lines 283-316 (Delete Task Flow)

### Implementation for User Story 5

- [ ] T031 [P] [US5] Implement delete_task(task_id) method in src/services/todo_manager.py returning (success, message, None) per plan.md lines 130-132
- [ ] T032 [US5] Implement handle_delete_task() function in src/cli/controller.py (prompt ID, validate, call service, display result) per cli-interface.md lines 283-316
- [ ] T033 [US5] Integrate delete_task option (4) into main application loop in src/main.py dispatching to handle_delete_task()

**Checkpoint**: All user stories (1-5) now independently functional - full CRUD operations available

---

## Phase 8: Application Lifecycle & Polish

**Purpose**: Implement startup, main loop, exit flow, and cross-cutting concerns

**Spec Reference**: spec.md lines 109-124 (Functional Requirements FR-001, FR-014, FR-015)
**Contract Reference**: cli-interface.md lines 13-58 (Application Lifecycle)

### Application Structure

- [ ] T034 [P] Create display_welcome() function in src/cli/menu.py with welcome banner per cli-interface.md lines 22-30
- [ ] T035 [P] Create display_goodbye() function in src/cli/menu.py with goodbye message per cli-interface.md lines 50-56
- [ ] T036 Create main application loop in src/main.py (while True: display menu, get choice, validate, dispatch, repeat until exit) per cli-interface.md lines 32-41
- [ ] T037 Implement exit handling in src/main.py (option 7 breaks loop, displays goodbye, terminates) per cli-interface.md lines 411-428
- [ ] T038 Add TodoManager initialization and welcome message to src/main.py startup sequence per cli-interface.md lines 15-20

### Error Handling & Edge Cases

**Spec Reference**: spec.md lines 95-103 (Edge Cases)
**Plan Reference**: plan.md lines 228-250 (Error Handling Implementation)

- [ ] T039 [P] Add error handling for non-numeric menu input in validate_menu_choice() per cli-interface.md lines 438-449
- [ ] T040 [P] Add error handling for out-of-range menu choice (not 1-7) in validate_menu_choice() per cli-interface.md lines 438-449
- [ ] T041 [P] Add error handling for non-numeric task ID in validate_task_id() per cli-interface.md lines 451-462
- [ ] T042 [P] Add error handling for empty description (whitespace only) in validate_description() per cli-interface.md lines 464-474
- [ ] T043 [P] Add error handling for description exceeding 500 characters in validate_description() per cli-interface.md lines 464-474

### Code Quality & Documentation

**Spec Reference**: Constitution - Quality Standards
**Plan Reference**: plan.md lines 331-340 (Code Quality Checks)

- [ ] T044 [P] Add docstrings to all public functions and classes following Google Python style guide per plan.md lines 331-340
- [ ] T045 [P] Add type hints to all function signatures in src/ modules per plan.md lines 331-340
- [ ] T046 [P] Review constants in src/config/constants.py for completeness (menu options, limits, messages) per plan.md lines 228-250
- [ ] T047 Ensure no hardcoded strings remain in CLI/service modules (all moved to constants.py) per plan.md lines 331-340

### Final Integration

- [ ] T048 Test complete application flow: startup → add task → view → mark complete → update → delete → exit per quickstart.md usage scenarios
- [ ] T049 Verify all error messages match cli-interface.md error message standards (lines 476-487)
- [ ] T050 Verify all success messages match cli-interface.md success message standards (lines 489-499)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User Story 1 (Phase 3): Can start after Foundational - No dependencies on other stories
  - User Story 2 (Phase 4): Can start after Foundational - No dependencies on other stories
  - User Story 3 (Phase 5): Can start after Foundational - No dependencies on other stories
  - User Story 4 (Phase 6): Can start after Foundational - No dependencies on other stories
  - User Story 5 (Phase 7): Can start after Foundational - No dependencies on other stories
- **Application Lifecycle (Phase 8)**: Depends on at least User Stories 1 and 2 completion for MVP

### User Story Dependencies

- **User Story 1 (Add)**: Independent - Can implement alone
- **User Story 2 (View)**: Independent - Can implement alone (shows empty list if no tasks)
- **User Story 3 (Mark)**: Independent - Can implement alone (requires tasks exist, but doesn't depend on US1 implementation)
- **User Story 4 (Update)**: Independent - Can implement alone (requires tasks exist, but doesn't depend on US1 implementation)
- **User Story 5 (Delete)**: Independent - Can implement alone (requires tasks exist, but doesn't depend on US1 implementation)

**All user stories are independently testable** - you can implement just US1 and US2 for MVP, then add others incrementally.

### Task-Level Dependencies

#### Setup Phase (T001-T003)
- T001 must complete before T002 (need directories before creating __init__ files)
- T002 and T003 can run in parallel after T001

#### Foundational Phase (T004-T013)
- T004 must complete before T005, T006 (Task class needed for validation and methods)
- T005, T006 can run in parallel after T004
- T007 independent (can run in parallel with T004-T006)
- T008, T009, T010 can all run in parallel (different display functions)
- T011, T012, T013 can all run in parallel (different validation functions)

#### User Story 1 (T014-T017)
- T014, T015 can run in parallel (add_task and _find_task are independent)
- T016 depends on T014, T015 (controller needs service methods)
- T017 depends on T016 (main loop integration needs handler)

#### User Story 2 (T018-T022)
- T018, T019, T020 can all run in parallel (service method and display functions independent)
- T021 depends on T018, T019, T020 (controller needs all components)
- T022 depends on T021 (main loop integration needs handler)

#### User Story 3 (T023-T027)
- T023, T024 can run in parallel (independent service methods)
- T025, T026 can run in parallel after T023, T024 (both handlers depend on service methods)
- T027 depends on T025, T026 (main loop integration needs both handlers)

#### User Story 4 (T028-T030)
- T028, T029 independent initially, but T029 depends on T028 for integration
- T030 depends on T029 (main loop integration needs handler)

#### User Story 5 (T031-T033)
- T031, T032 independent initially, but T032 depends on T031 for integration
- T033 depends on T032 (main loop integration needs handler)

#### Application Lifecycle (T034-T050)
- T034, T035 can run in parallel (independent display functions)
- T036 depends on all user story handlers (T017, T022, T027, T030, T033)
- T037, T038 depend on T034, T035, T036 (exit and startup need full loop structure)
- T039-T043 can all run in parallel (independent error handling additions)
- T044-T047 can all run in parallel (independent code quality tasks)
- T048-T050 must run sequentially at the end (integration and verification)

### Parallel Execution Opportunities

Within each phase, tasks marked [P] can run in parallel:

**Setup Phase**:
```bash
# After T001 completes:
Task: T002 - Create __init__.py files
Task: T003 - Create constants.py
```

**Foundational Phase**:
```bash
# After T004 completes:
Task: T005 - Add Task validation
Task: T006 - Add Task display methods

# Independently:
Task: T007 - Initialize TodoManager
Task: T008 - Create display_menu()
Task: T009 - Create display_error()
Task: T010 - Create display_success()
Task: T011 - Create validate_menu_choice()
Task: T012 - Create validate_task_id()
Task: T013 - Create validate_description()
```

**User Story 1**:
```bash
# Can run in parallel:
Task: T014 - Implement add_task() service method
Task: T015 - Implement _find_task() helper
```

**User Story 2**:
```bash
# Can run in parallel:
Task: T018 - Implement get_all_tasks() service method
Task: T019 - Implement display_task_list()
Task: T020 - Implement display_empty_list()
```

**User Story 3**:
```bash
# Can run in parallel:
Task: T023 - Implement mark_task_complete()
Task: T024 - Implement mark_task_incomplete()

# Then in parallel:
Task: T025 - Implement handle_mark_complete()
Task: T026 - Implement handle_mark_incomplete()
```

**User Story 4 & 5**:
```bash
# Can run in parallel:
Task: T028 - Implement update_task()
Task: T031 - Implement delete_task()
```

**Polish Phase**:
```bash
# Can run in parallel:
Task: T034 - Create display_welcome()
Task: T035 - Create display_goodbye()
Task: T039-T043 - All error handling additions
Task: T044-T047 - All code quality tasks
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

**Minimum Viable Product** - Delivers core value with minimal scope:

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T013)
3. Complete Phase 3: User Story 1 - Add Tasks (T014-T017)
4. Complete Phase 4: User Story 2 - View Tasks (T018-T022)
5. Complete Phase 8 (partial): T034-T038 (Application lifecycle for add and view only)
6. **STOP and VALIDATE**: Test User Stories 1 & 2 independently
7. Demo/deploy if ready - users can add and view tasks (basic utility achieved)

**MVP Task Count**: 38 tasks (T001-T013 + T014-T022 + T034-T038)

### Incremental Delivery (Add One Story at a Time)

After MVP is validated:

1. **Iteration 2**: Add User Story 3 (Mark Complete/Incomplete)
   - Tasks T023-T027
   - Test independently - users can now track progress
   - Deploy/demo

2. **Iteration 3**: Add User Story 4 (Update Tasks)
   - Tasks T028-T030
   - Test independently - users can now correct mistakes
   - Deploy/demo

3. **Iteration 4**: Add User Story 5 (Delete Tasks)
   - Tasks T031-T033
   - Test independently - users can now maintain their list
   - Deploy/demo

4. **Iteration 5**: Polish & Quality
   - Tasks T039-T050 (error handling, quality, final integration)
   - Full application ready for production

### Parallel Team Strategy

With multiple developers working simultaneously:

1. **Team completes Setup + Foundational together** (T001-T013)
2. **Once Foundational is done, parallelize user stories**:
   - Developer A: User Story 1 (T014-T017)
   - Developer B: User Story 2 (T018-T022)
   - Developer C: User Story 3 (T023-T027)
   - Developer D: User Story 4 (T028-T030)
   - Developer E: User Story 5 (T031-T033)
3. **Team merges and tests integration**
4. **Team completes Application Lifecycle together** (T034-T050)

This approach maximizes parallelization while maintaining independence.

---

## Notes

- **[P] tasks**: Different files, no dependencies on incomplete work
- **[Story] label**: Maps task to specific user story for traceability
- **File paths**: All paths are explicit and relative to repository root
- **Each user story is independently completable and testable**
- **Foundational phase (T004-T013) is BLOCKING** - no story work can begin until complete
- **MVP = User Stories 1 + 2** - minimal but valuable (add and view tasks)
- **Recommended order**: Setup → Foundational → US1 → US2 → US3 → US4 → US5 → Polish
- **Commit after each user story completion** for clear incremental progress
- **Stop at any checkpoint** to validate story independently before proceeding
- **Avoid**: vague tasks, same-file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 50 tasks
**Breakdown by Phase**:
- Setup: 3 tasks (T001-T003)
- Foundational: 10 tasks (T004-T013)
- User Story 1 (P1): 4 tasks (T014-T017)
- User Story 2 (P1): 5 tasks (T018-T022)
- User Story 3 (P2): 5 tasks (T023-T027)
- User Story 4 (P3): 3 tasks (T028-T030)
- User Story 5 (P3): 3 tasks (T031-T033)
- Application Lifecycle & Polish: 17 tasks (T034-T050)

**Parallel Opportunities**: 25 tasks marked [P] can run in parallel (50% of total)

**MVP Scope**: 38 tasks (Setup + Foundational + US1 + US2 + partial Lifecycle)

**Independent Test Points**: Each of 5 user stories can be tested independently

**Estimated LOC**: ~500 lines total per plan.md (achievable with this task breakdown)
