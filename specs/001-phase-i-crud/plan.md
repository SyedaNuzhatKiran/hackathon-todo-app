# Implementation Plan: Phase I - Simple CRUD Todo Console App

**Branch**: `001-phase-i-crud` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-phase-i-crud/spec.md`

## Summary

Phase I delivers a single-user, in-memory Python console application for managing a todo list. Users interact through a numbered menu interface to perform CRUD operations (Add, View, Update, Delete, Mark Complete/Incomplete) on tasks. All data resides in memory using Python built-in data structures with no external storage. The application follows clean architecture principles with clear separation between data management (TodoManager service) and user interface (CLI controller).

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (Python standard library only)
**Storage**: In-memory (Python list and dictionary structures)
**Testing**: pytest with pytest-cov (if tests requested in implementation phase)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: Instant response (<100ms) for all operations with up to 1000 tasks
**Constraints**: <1 second startup time, <50MB memory footprint, no external dependencies
**Scale/Scope**: Single-user session, 1000 tasks maximum, ~500 LOC total

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Compliance

| Principle | Requirement | Status | Notes |
| --------- | ----------- | ------ | ----- |
| **Phase Governance** | No Phase II+ features | ✅ PASS | No database, no auth, no web/API, no persistence |
| **Phase Governance** | In-memory storage only | ✅ PASS | Using Python list/dict structures |
| **Phase Governance** | Console interface only | ✅ PASS | Text-based menu with stdin/stdout |
| **Technology Stack** | Python 3.11+ | ✅ PASS | Constitutional requirement met |
| **Technology Stack** | No external dependencies Phase I | ✅ PASS | Standard library only |
| **Architectural Principles** | Clean architecture | ✅ PASS | Separation: models, services, CLI |
| **Architectural Principles** | Clear separation of concerns | ✅ PASS | Data layer separate from UI layer |
| **Quality Standards** | No hardcoded values | ✅ PASS | Constants module for configuration |
| **Quality Standards** | Meaningful names | ✅ PASS | Descriptive function/variable names |
| **Quality Standards** | Single responsibility | ✅ PASS | Each module has one clear purpose |

### Architecture Decisions

| Decision | Rationale | Alternatives Considered |
| -------- | --------- | ---------------------- |
| **In-memory list storage** | Constitutional Phase I requirement; simplest possible storage | Dictionary-based (rejected: overkill for sequential IDs) |
| **Sequential integer IDs** | Simplest unique identifier strategy; predictable for users | UUID (rejected: overkill), hash-based (rejected: unnecessary complexity) |
| **Service layer pattern** | Separates business logic from UI per clean architecture | Direct manipulation in CLI (rejected: violates separation of concerns) |
| **Menu loop with input validation** | Standard console UI pattern; explicit error handling | REPL-style (rejected: less intuitive for basic users) |
| **Enum for menu options** | Type-safe, maintainable option handling | String constants (rejected: less robust), magic numbers (rejected: unclear) |

**All gates PASS** - No constitutional violations. Ready for Phase 0 research.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-i-crud/
├── plan.md              # This file (implementation strategy)
├── research.md          # Phase 0: Technical decisions and patterns
├── data-model.md        # Phase 1: Task entity and state management
├── quickstart.md        # Phase 1: Setup and usage instructions
└── contracts/           # Phase 1: CLI interface contract
    └── cli-interface.md
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── __init__.py
│   └── task.py          # Task data class with validation
├── services/
│   ├── __init__.py
│   └── todo_manager.py  # Business logic: CRUD operations
├── cli/
│   ├── __init__.py
│   ├── menu.py          # Menu display and option handling
│   └── controller.py    # Input/output orchestration
├── config/
│   ├── __init__.py
│   └── constants.py     # Configuration values (limits, messages)
└── main.py              # Application entry point

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py
│   ├── test_todo_manager.py
│   └── test_menu.py
└── integration/
    ├── __init__.py
    └── test_app_flow.py
```

**Structure Decision**: Single project structure chosen (Option 1 from template) because Phase I is a simple console application with no frontend/backend split. All code resides under `src/` with clear module separation following clean architecture: `models/` for data entities, `services/` for business logic, `cli/` for user interface, and `config/` for constants.

## Complexity Tracking

> **No violations** - all architectural decisions comply with constitutional principles.

## Phase 0: Research & Technical Decisions

### Research Scope

All technical decisions for Phase I are straightforward with no ambiguities requiring research:

1. **Data structure choice**: Python list for task storage (standard library, ordered, simple)
2. **ID generation**: Sequential integers starting at 1 (simplest unique identifier)
3. **Input validation**: Built-in str methods and try/except (standard Python patterns)
4. **Menu control flow**: while loop with match/case (Python 3.10+ feature, clean dispatch)

### Key Technical Decisions

**Decision 1: Task Storage - Python List**

- **Choice**: Store tasks in a Python list (ordered collection)
- **Rationale**:
  - Simple and idiomatic for Phase I requirements
  - Preserves insertion order (creation order visible to users)
  - Fast lookups for small collections (<1000 items per spec)
  - No external dependencies required
- **Alternatives**:
  - Dictionary with ID keys: More complex, unnecessary for sequential IDs
  - Custom linked list: Over-engineered for Phase I scope
- **Trade-offs**: O(n) lookup by ID acceptable for Phase I scale (max 1000 tasks)

**Decision 2: ID Generation Strategy**

- **Choice**: Auto-incrementing integer counter starting at 1
- **Rationale**:
  - User-friendly (simple numbers: 1, 2, 3...)
  - Easy to type in console interface
  - Deterministic and predictable
  - No collision risk with counter-based approach
- **Implementation**: Track `next_id` counter, increment after each task creation
- **Alternatives**:
  - UUID: Overkill, not user-friendly for console input
  - Timestamp-based: Risk of collisions, not user-friendly
  - Hash-based: Unnecessary complexity

**Decision 3: ID Reuse After Deletion**

- **Choice**: Do NOT reuse IDs after deletion
- **Rationale**:
  - Prevents user confusion (ID 5 deleted, then new task gets ID 5)
  - Simpler implementation (no gap tracking)
  - Matches user mental model (IDs are permanent identifiers)
- **Trade-off**: IDs can grow large in long sessions (acceptable for Phase I session scope)

**Decision 4: CLI Control Flow**

- **Choice**: Main menu loop with numbered options and input validation
- **Rationale**:
  - Intuitive for all users (numbered menu is universal pattern)
  - Clear error handling at input boundary
  - Easy to test (predictable input/output)
- **Flow**:
  ```
  1. Display menu with numbered options
  2. Get user input (string)
  3. Validate input (numeric, within range)
  4. Dispatch to appropriate handler
  5. Execute operation
  6. Display result
  7. Return to menu (loop)
  ```

**Decision 5: Error Handling Strategy**

- **Choice**: Validate at boundaries, return Result-style tuples
- **Rationale**:
  - Catch invalid input at CLI layer before reaching service layer
  - Service methods return (success: bool, message: str, data: Optional)
  - No exceptions for user errors (use exceptions only for system errors)
  - Clear error messages guide user to correction
- **Validation Points**:
  - Menu option selection (numeric, in range 1-7)
  - Task description (non-empty, length 1-500 chars)
  - Task ID (numeric, exists in task list)

**Decision 6: Module Responsibility Boundaries**

- **models/task.py**: Data structure only, no business logic
  - Task dataclass with fields (id, description, is_complete, created_at)
  - Field validation (description length)
  - No CRUD operations

- **services/todo_manager.py**: Business logic, no UI concerns
  - CRUD operations (add, get_all, update, delete, mark_complete, mark_incomplete)
  - ID generation and uniqueness
  - Task lookup and validation
  - Returns structured results (success, message, data)

- **cli/menu.py**: Display only, no business logic
  - Print menu options
  - Print task lists
  - Print messages (success, error)
  - Format output for console

- **cli/controller.py**: Orchestration, no business logic or display details
  - Main application loop
  - Get user input
  - Validate input format
  - Dispatch to service methods
  - Pass results to menu for display

## Phase 1: Design Artifacts

### Data Model

See [data-model.md](./data-model.md) for complete entity definitions.

**Task Entity**:
```python
@dataclass
class Task:
    id: int
    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

**Validation Rules**:
- `id`: Positive integer, unique, auto-generated
- `description`: Non-empty string, 1-500 characters
- `is_complete`: Boolean, default False
- `created_at`: Datetime, auto-set on creation

**State Transitions**:
- New Task: `is_complete = False`
- Mark Complete: `is_complete = False → True`
- Mark Incomplete: `is_complete = True → False`
- Update: Description changes, `is_complete` unchanged
- Delete: Task removed from list (no state change)

### Service Layer Contract

**TodoManager Class**:

All methods return `(success: bool, message: str, data: Optional[Any])`

- `add_task(description: str) → (bool, str, Optional[Task])`
  - Success: Returns (True, "Task added successfully", Task)
  - Failure: Returns (False, "Task description cannot be empty", None)

- `get_all_tasks() → (bool, str, List[Task])`
  - Always succeeds: Returns (True, "", [Task, ...])
  - Empty list: Returns (True, "", [])

- `update_task(task_id: int, new_description: str) → (bool, str, Optional[Task])`
  - Success: Returns (True, "Task updated successfully", Task)
  - ID not found: Returns (False, f"Task ID {task_id} not found", None)
  - Empty description: Returns (False, "Task description cannot be empty", None)

- `delete_task(task_id: int) → (bool, str, None)`
  - Success: Returns (True, f"Task ID {task_id} deleted successfully", None)
  - ID not found: Returns (False, f"Task ID {task_id} not found", None)

- `mark_task_complete(task_id: int) → (bool, str, Optional[Task])`
  - Success: Returns (True, f"Task ID {task_id} marked complete", Task)
  - ID not found: Returns (False, f"Task ID {task_id} not found", None)

- `mark_task_incomplete(task_id: int) → (bool, str, Optional[Task])`
  - Success: Returns (True, f"Task ID {task_id} marked incomplete", Task)
  - ID not found: Returns (False, f"Task ID {task_id} not found", None)

### CLI Interface Contract

See [contracts/cli-interface.md](./contracts/cli-interface.md) for complete interface specification.

**Menu Options**:
```
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
```

**Interaction Patterns**:

- **Add Task Flow**:
  1. User selects option 1
  2. System prompts: "Enter task description:"
  3. User enters description
  4. System validates (non-empty, ≤500 chars)
  5. System displays: "Task added successfully (ID: N)" OR error message
  6. Return to main menu

- **View Tasks Flow**:
  1. User selects option 2
  2. System displays all tasks formatted:
     ```
     ID | Status      | Description
     ---|-------------|------------------
     1  | Incomplete  | Buy groceries
     2  | Complete    | ✓ Finish report
     3  | Incomplete  | Call dentist
     ```
  3. If empty: "Your todo list is empty"
  4. Return to main menu

- **Update/Delete/Mark Flows**:
  1. User selects option (3, 4, 5, or 6)
  2. System prompts: "Enter task ID:"
  3. User enters ID
  4. System validates (numeric, exists)
  5. If Update: System prompts "Enter new description:", validates
  6. System executes operation
  7. System displays success OR error message
  8. Return to main menu

### Error Handling Implementation

**Input Validation (CLI Layer)**:
```python
def validate_menu_choice(input_str: str) → (bool, int, str):
    """Returns (valid, choice, error_message)"""
    if not input_str.isdigit():
        return (False, 0, "Invalid input. Please enter a number.")
    choice = int(input_str)
    if choice < 1 or choice > 7:
        return (False, 0, "Invalid choice. Please select 1-7.")
    return (True, choice, "")

def validate_task_id(input_str: str) → (bool, int, str):
    """Returns (valid, task_id, error_message)"""
    if not input_str.isdigit():
        return (False, 0, "Invalid ID. Please enter a number.")
    return (True, int(input_str), "")

def validate_description(desc: str) → (bool, str):
    """Returns (valid, error_message)"""
    if not desc or desc.strip() == "":
        return (False, "Task description cannot be empty.")
    if len(desc) > 500:
        return (False, "Task description too long (max 500 characters).")
    return (True, "")
```

**Error Message Standards**:
- Descriptive: Explain what went wrong
- Actionable: Tell user how to fix it
- Consistent: Same format for similar errors
- User-friendly: No technical jargon or stack traces

### Application Flow

**Startup**:
1. Import modules
2. Initialize TodoManager instance
3. Print welcome message
4. Enter main menu loop

**Main Loop**:
```python
while True:
    display_menu()
    choice = get_user_input("Enter your choice: ")

    if not valid_choice(choice):
        display_error("Invalid choice. Please select 1-7.")
        continue

    if choice == 7:  # Exit
        display_message("Goodbye!")
        break

    handle_choice(choice)  # Dispatch to appropriate handler
```

**Shutdown**:
1. User selects Exit (option 7)
2. Display goodbye message
3. Exit loop
4. Program terminates (all data lost)

## Quick Start

See [quickstart.md](./quickstart.md) for detailed setup and usage instructions.

**Prerequisites**:
- Python 3.11 or higher installed
- Terminal/console access

**Run Application**:
```bash
# From repository root
python src/main.py
```

**Basic Usage**:
1. Select option 1 to add your first task
2. Select option 2 to view all tasks
3. Select option 5 or 6 to mark tasks complete/incomplete
4. Select option 3 to update a task description
5. Select option 4 to delete a task
6. Select option 7 to exit

## Implementation Notes

### Development Approach

1. **Start with models**: Implement Task dataclass with validation
2. **Build service layer**: Implement TodoManager with all CRUD operations
3. **Test service layer**: Verify business logic independent of UI
4. **Build CLI layer**: Implement menu display and controller
5. **Integration test**: Verify end-to-end flows
6. **Refinement**: Error messages, formatting, edge cases

### Testing Strategy (if tests requested)

- **Unit Tests**: Each service method tested independently with mocked data
- **Integration Tests**: Full user flows from menu selection to display
- **Edge Cases**: Empty lists, invalid inputs, boundary values (500 char limit)
- **Coverage Goal**: 80%+ per constitutional standards

### Code Quality Checks

- **Linting**: Run `ruff check src/` before commits
- **Formatting**: Run `black src/` before commits
- **Type Checking**: Run `mypy src/` before commits
- **No hardcoded values**: All constants in `config/constants.py`
- **Docstrings**: All public functions and classes documented

### Future Phase Preparation (DO NOT IMPLEMENT IN PHASE I)

Phase I must remain strictly scoped. The following are explicitly OUT OF SCOPE:

- ❌ File persistence or database storage (Phase II)
- ❌ User authentication or multi-user support (Phase II)
- ❌ Web interface or REST API (Phase II)
- ❌ Natural language processing or AI features (Phase III)
- ❌ Event sourcing or message queues (Phase IV)
- ❌ Microservices or container orchestration (Phase V)

The clean architecture established in Phase I will enable future phase evolution, but NO Phase II+ features may be implemented during Phase I development.

## Phase 1 Completion Checklist

- [ ] data-model.md created with Task entity definition
- [ ] contracts/cli-interface.md created with complete CLI specification
- [ ] quickstart.md created with setup and usage instructions
- [ ] All NEEDS CLARIFICATION items resolved (none remaining)
- [ ] Constitution Check re-validated (all gates PASS)
- [ ] Agent context updated (if applicable)
- [ ] Ready for `/sp.tasks` command to generate implementation tasks

---

**Status**: Phase 1 (Design) complete. Ready for task generation.

**Next Command**: `/sp.tasks` to generate ordered implementation tasks based on this plan.
