"""Configuration constants for the Todo List Manager.

This module contains all configuration values, menu options, error messages,
and success messages used throughout the application.
"""

# Task constraints
MAX_DESCRIPTION_LENGTH = 500

# Menu options
MENU_OPTIONS = {
    1: "Add Task",
    2: "View Tasks",
    3: "Update Task",
    4: "Delete Task",
    5: "Mark Task Complete",
    6: "Mark Task Incomplete",
    7: "Exit",
}

# Error messages
ERROR_MESSAGES = {
    "invalid_input": "Invalid input. Please enter a number.",
    "invalid_choice": "Invalid choice. Please select 1-7.",
    "invalid_id": "Invalid ID. Please enter a number.",
    "task_not_found": "Task ID {task_id} not found",
    "empty_description": "Task description cannot be empty",
    "description_too_long": "Task description too long ({length} chars, max {max_length})",
}

# Success messages
SUCCESS_MESSAGES = {
    "task_added": "Task added successfully (ID: {task_id})",
    "task_updated": "Task {task_id} updated successfully",
    "task_deleted": "Task {task_id} deleted successfully",
    "task_marked_complete": "Task {task_id} marked complete",
    "task_marked_incomplete": "Task {task_id} marked incomplete",
}

# Display symbols
SYMBOL_SUCCESS = "✅"
SYMBOL_ERROR = "❌"
SYMBOL_COMPLETE = "✓"
SYMBOL_INCOMPLETE = " "

# Display messages
EMPTY_LIST_MESSAGE = "Your todo list is empty.\nAdd your first task using option 1!"
WELCOME_BANNER = """========================================
    Todo List Manager - Phase I
========================================

Welcome! Manage your tasks with ease.
"""

GOODBYE_MESSAGE = """========================================
Thank you for using Todo List Manager!
All tasks have been cleared from memory.
========================================"""

MENU_HEADER = """========================================
           MAIN MENU
========================================
"""

MENU_FOOTER = """========================================
Enter your choice (1-7): """
