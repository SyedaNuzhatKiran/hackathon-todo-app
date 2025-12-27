# Quick Start Guide: Phase I Todo Console App

**Feature**: Phase I - Simple CRUD Todo Console App
**Date**: 2025-12-27
**Version**: 1.0.0

## Overview

This guide provides setup instructions and usage examples for the Phase I Todo Console Application. The application is a simple, in-memory todo list manager that runs in your terminal.

## Prerequisites

**Required**:
- Python 3.11 or higher
- Terminal/console access (Windows Command Prompt, PowerShell, macOS Terminal, Linux shell)

**Optional** (for development):
- pytest (for running tests)
- ruff (for linting)
- black (for code formatting)
- mypy (for type checking)

### Check Python Version

```bash
python --version
# Expected output: Python 3.11.x or higher
```

If Python 3.11+ is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **macOS**: Install via Homebrew: `brew install python@3.11`
- **Linux**: Install via package manager: `sudo apt install python3.11`

## Installation

### 1. Clone or Download Repository

```bash
# If using git
git clone <repository-url>
cd todo-app

# Or download and extract ZIP file, then navigate to directory
cd todo-app
```

### 2. Verify Project Structure

Ensure the following directories exist:

```
todo-app/
├── src/
│   ├── models/
│   ├── services/
│   ├── cli/
│   ├── config/
│   └── main.py
└── tests/
    ├── unit/
    └── integration/
```

### 3. No Dependencies Required

Phase I uses only Python standard library. No `pip install` or virtual environment setup needed.

## Running the Application

### Quick Start

From the repository root directory:

```bash
python src/main.py
```

**Expected Output**:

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

### Alternative Methods

**Using Python module syntax**:
```bash
python -m src.main
```

**Making main.py executable** (Unix-like systems):
```bash
chmod +x src/main.py
./src/main.py
```

## Basic Usage

### Adding Your First Task

1. Launch the application
2. Select option `1` (Add Task)
3. Enter a task description, e.g., "Buy groceries"
4. Press Enter

**Example Session**:
```
Enter your choice (1-7): 1
Enter task description: Buy groceries

✅ Task added successfully (ID: 1)

[Returns to main menu]
```

### Viewing Your Tasks

1. Select option `2` (View Tasks)
2. All tasks are displayed with ID, status, and description

**Example Output**:
```
Enter your choice (1-7): 2

========================================
              YOUR TASKS
========================================

ID | Status      | Description
---|-------------|------------------------------------
1  | Incomplete  | Buy groceries

========================================
Total tasks: 1 (0 complete, 1 incomplete)
========================================
```

### Marking a Task Complete

1. Select option `5` (Mark Task Complete)
2. Enter the task ID, e.g., `1`
3. Press Enter

**Example Session**:
```
Enter your choice (1-7): 5
Enter task ID: 1

✅ Task 1 marked complete

[Returns to main menu]
```

### Updating a Task

1. Select option `3` (Update Task)
2. Enter the task ID
3. Enter the new description
4. Press Enter

**Example Session**:
```
Enter your choice (1-7): 3
Enter task ID: 1
Enter new description: Buy organic groceries

✅ Task 1 updated successfully

[Returns to main menu]
```

### Deleting a Task

1. Select option `4` (Delete Task)
2. Enter the task ID
3. Press Enter

**Example Session**:
```
Enter your choice (1-7): 4
Enter task ID: 1

✅ Task 1 deleted successfully

[Returns to main menu]
```

### Exiting the Application

1. Select option `7` (Exit)
2. Application terminates with goodbye message

**Example Output**:
```
Enter your choice (1-7): 7

========================================
Thank you for using Todo List Manager!
All tasks have been cleared from memory.
========================================
```

**IMPORTANT**: All tasks are stored in memory only. When you exit, all data is lost.

## Common Use Cases

### Morning Planning Session

```
1. Launch app
2. Add task: "Review emails"
3. Add task: "Team standup at 10am"
4. Add task: "Finish project report"
5. Add task: "Lunch meeting with client"
6. View tasks (option 2) to see your day's plan
7. Exit (or leave running)
```

### Tracking Progress Throughout the Day

```
1. View tasks (option 2)
2. Mark completed task as complete (option 5)
3. View tasks again to see updated status
4. Add new tasks as they come up (option 1)
5. Update task details if plans change (option 3)
```

### End of Day Cleanup

```
1. View tasks (option 2)
2. Delete completed tasks you don't need to track (option 4)
3. Update tomorrow's tasks with more details (option 3)
4. Exit (all data cleared for fresh start tomorrow)
```

## Troubleshooting

### Application Won't Start

**Error**: `python: command not found`
- **Solution**: Python not installed or not in PATH. Install Python 3.11+ and ensure it's added to your system PATH.

**Error**: `ModuleNotFoundError: No module named 'src'`
- **Solution**: You're not in the repository root directory. Navigate to `todo-app/` directory before running.

**Error**: `SyntaxError: invalid syntax`
- **Solution**: Python version is too old. Phase I requires Python 3.11+. Check with `python --version`.

### Input Not Working

**Issue**: After entering a menu choice, nothing happens
- **Solution**: Make sure to press Enter after typing your choice.

**Issue**: Special characters causing errors
- **Solution**: Task descriptions support all Unicode characters. If you encounter issues, try simpler ASCII text first.

### Application Behaving Unexpectedly

**Issue**: Task IDs seem to skip numbers
- **Expected Behavior**: IDs are never reused after deletion. If you delete task 3, the next new task will NOT be task 3.

**Issue**: Cannot find a task I just added
- **Solution**: Use option 2 (View Tasks) to see all tasks and their IDs. Then use the correct ID for operations.

**Issue**: Tasks disappeared after exiting
- **Expected Behavior**: Phase I stores data in memory only. All tasks are lost when the application exits.

## Tips and Best Practices

### Effective Task Descriptions

**Good Examples**:
- "Buy milk, eggs, bread at grocery store"
- "Call dentist to schedule annual checkup"
- "Review Q4 budget report by Friday 5pm"
- "Prepare slides for Monday presentation"

**Avoid**:
- Empty descriptions (not allowed)
- Extremely vague descriptions like "Do thing" (allowed but not useful)
- Descriptions over 500 characters (not allowed)

### Managing Many Tasks

- **Add all tasks first**, then mark complete as you finish
- **View tasks frequently** to stay oriented
- **Delete old completed tasks** to keep list focused
- **Update tasks** with more details as you learn more

### Session Management

- **Keep application open** throughout your work session to retain tasks
- **Close and restart** at end of day for a fresh start (all data cleared)
- **Use consistent IDs**: Remember that IDs don't change even if you delete other tasks

## Known Limitations

Phase I is intentionally simple. The following are expected limitations:

- ❌ No persistence: All data lost on exit
- ❌ No file saving: Cannot export or save tasks
- ❌ No multi-user: Only one person can use at a time
- ❌ No search: Must view all tasks to find one
- ❌ No filtering: Cannot filter by status or keyword
- ❌ No sorting: Tasks shown in creation order only
- ❌ No due dates: Cannot set deadlines
- ❌ No priorities: All tasks treated equally
- ❌ No categories: Cannot organize tasks into groups
- ❌ No undo: All operations are final

These limitations will be addressed in future phases (Phase II through Phase V).

## Development Tasks

### Running Tests (if implemented)

```bash
# Run all tests
pytest tests/

# Run with coverage report
pytest --cov=src tests/

# Run only unit tests
pytest tests/unit/

# Run only integration tests
pytest tests/integration/
```

### Code Quality Checks

```bash
# Linting with ruff
ruff check src/

# Auto-fix linting issues
ruff check --fix src/

# Format code with black
black src/

# Type checking with mypy
mypy src/
```

### Project Structure Overview

```
src/
├── models/
│   └── task.py           # Task data structure
├── services/
│   └── todo_manager.py   # Business logic (CRUD operations)
├── cli/
│   ├── menu.py          # Display functions
│   └── controller.py    # Input handling and orchestration
├── config/
│   └── constants.py     # Configuration values
└── main.py              # Application entry point

tests/
├── unit/
│   ├── test_task.py
│   ├── test_todo_manager.py
│   └── test_menu.py
└── integration/
    └── test_app_flow.py
```

## Getting Help

### In-Application Help

- **Main menu** shows all available options
- **Error messages** explain what went wrong and how to fix it
- **Success messages** confirm when operations complete

### Common Questions

**Q: How do I save my tasks for later?**
A: Phase I does not support persistence. All tasks are lost when you exit. Persistence will be added in Phase II.

**Q: Can multiple people use this at the same time?**
A: No, Phase I is single-user only. Multi-user support comes in Phase II.

**Q: How many tasks can I add?**
A: Technically unlimited, but performance is optimal for up to 1000 tasks. The application will slow down with very large task lists.

**Q: Can I change the menu colors or appearance?**
A: Phase I uses plain text only. Rich formatting is not supported.

**Q: Why do task IDs skip numbers after I delete tasks?**
A: IDs are never reused for simplicity. This prevents confusion about which task is which.

## Next Steps

After familiarizing yourself with Phase I:

- **Phase II** (future): Database persistence, multi-user support, user authentication
- **Phase III** (future): AI-powered natural language task creation
- **Phase IV** (future): Event-driven architecture with real-time updates
- **Phase V** (future): Microservices deployment with Kubernetes

## Support

For issues or questions:
- Review the [specification](./spec.md) for feature details
- Check the [implementation plan](./plan.md) for architectural decisions
- Refer to the [CLI interface contract](./contracts/cli-interface.md) for detailed interaction patterns

---

**Version**: 1.0.0 | **Last Updated**: 2025-12-27 | **Phase**: I (CRUD Console App)
