# Todo List Manager - Phase I

This is my first todo-app spec.

A simple, in-memory Python console application for managing a todo list with basic CRUD operations.

## Features

- ✅ Add tasks with auto-generated IDs
- ✅ View all tasks with completion status
- ✅ Update task descriptions
- ✅ Delete tasks
- ✅ Mark tasks as complete or incomplete
- ✅ Clean console-based menu interface
- ✅ Input validation and error handling

## Requirements

- Python 3.11 or higher
- No external dependencies (uses Python standard library only)

## Installation

1. Clone or download this repository
2. Navigate to the project directory

```bash
cd todo-app
```

3. Verify Python version:

```bash
python --version
# Should show Python 3.11.x or higher
```

## Running the Application

From the repository root directory:

```bash
python src/main.py
```

Or using the module syntax:

```bash
python -m src.main
```

## Usage

### Main Menu

When you launch the application, you'll see the main menu:

```
========================================
    Todo List Manager - Phase I
========================================

Welcome! Manage your tasks with ease.

========================================
           MAIN MENU
========================================

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

========================================
Enter your choice (1-7):
```

### Adding a Task

1. Select option `1` (Add Task)
2. Enter a task description (1-500 characters)
3. The system assigns a unique ID and confirms creation

Example:
```
Enter your choice (1-7): 1
Enter task description: Buy groceries

✅ Task added successfully (ID: 1)
```

### Viewing Tasks

1. Select option `2` (View Tasks)
2. All tasks are displayed in a formatted table

Example:
```
========================================
              YOUR TASKS
========================================

ID   | Status       | Description
-----|--------------|--------------------------------------------------
1    | Incomplete   | Buy groceries
2    | Complete    ✓| Finish report
3    | Incomplete   | Call dentist

========================================
Total tasks: 3 (1 complete, 2 incomplete)
========================================
```

### Updating a Task

1. Select option `3` (Update Task)
2. Enter the task ID
3. Enter the new description

Example:
```
Enter your choice (1-7): 3
Enter task ID: 1
Enter new description: Buy organic groceries

✅ Task 1 updated successfully
```

### Deleting a Task

1. Select option `4` (Delete Task)
2. Enter the task ID

Example:
```
Enter your choice (1-7): 4
Enter task ID: 2

✅ Task 2 deleted successfully
```

### Marking Tasks Complete/Incomplete

1. Select option `5` (Mark Complete) or `6` (Mark Incomplete)
2. Enter the task ID

Example:
```
Enter your choice (1-7): 5
Enter task ID: 1

✅ Task 1 marked complete
```

### Exiting

1. Select option `7` (Exit)
2. All data is cleared from memory

**Important**: All tasks are stored in memory only. When you exit the application, all data is permanently lost.

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task data model
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_manager.py  # Business logic
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── menu.py          # Display functions
│   │   └── controller.py    # Input handling
│   └── config/
│       ├── __init__.py
│       └── constants.py     # Configuration values
├── specs/                    # Design documentation
│   └── 001-phase-i-crud/
│       ├── spec.md
│       ├── plan.md
│       ├── tasks.md
│       ├── data-model.md
│       ├── quickstart.md
│       └── contracts/
└── README.md                 # This file
```

## Architecture

Phase I follows clean architecture principles with clear separation of concerns:

- **Models Layer** (`src/models/`): Task dataclass with validation
- **Services Layer** (`src/services/`): Business logic for CRUD operations
- **CLI Layer** (`src/cli/`): User interface components (menu, controller)
- **Config Layer** (`src/config/`): Application constants and messages

## Design Decisions

- **In-memory storage**: Python list with sequential integer IDs
- **ID generation**: Auto-incrementing counter starting at 1 (no reuse after deletion)
- **Error handling**: Validation at boundaries, result tuples from services
- **Menu interface**: Numbered options with clear prompts and feedback

## Limitations (Phase I)

Phase I is intentionally simple. The following are expected limitations:

- ❌ No persistence: All data lost on exit
- ❌ No file saving: Cannot export or save tasks
- ❌ No multi-user: Single user only
- ❌ No search or filtering
- ❌ No sorting or reordering
- ❌ No due dates, priorities, or categories

These limitations will be addressed in future phases (Phase II through Phase V).

## Error Handling

The application handles the following error cases gracefully:

- Empty task descriptions
- Task descriptions exceeding 500 characters
- Invalid menu choices (non-numeric or out of range)
- Invalid task IDs (non-numeric or non-existent)
- Operations on empty task list

All errors display clear, user-friendly messages explaining what went wrong.

## Development

### Code Quality

The codebase follows these standards:

- Type hints on all function signatures
- Docstrings for all public functions and classes
- No hardcoded strings (all in `constants.py`)
- Clear separation of responsibilities
- Single responsibility per module

### Testing

To manually test the application, follow the acceptance scenarios in `specs/001-phase-i-crud/spec.md`.

Example test flow:
1. Launch application
2. Add task: "Buy groceries"
3. View tasks → Confirm task 1 appears
4. Mark task 1 complete
5. View tasks → Confirm checkmark appears
6. Update task 1 to "Buy organic groceries"
7. View tasks → Confirm description updated
8. Delete task 1
9. View tasks → Confirm list empty
10. Exit → Confirm goodbye message

## Future Phases

- **Phase II**: Database persistence, multi-user support, authentication
- **Phase III**: AI-powered natural language task creation
- **Phase IV**: Event-driven architecture with real-time updates
- **Phase V**: Microservices deployment with Kubernetes

## License

This project is part of the "Evolution of Todo" educational series demonstrating spec-driven development practices.

## Contributing

This project follows strict spec-driven development:
1. All changes must start with an updated specification
2. Specifications must be approved before implementation
3. No features may be added without spec approval
4. Implementation must match approved specifications exactly

See `.specify/memory/constitution.md` for development principles.
