"""Main application entry point for Todo List Manager.

This module contains the main application loop and entry point.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from services.todo_manager import TodoManager
from cli.menu import display_welcome, display_goodbye, display_menu, display_error
from cli.controller import (
    validate_menu_choice,
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_mark_complete,
    handle_mark_incomplete,
)


def main() -> None:
    """Main application function - runs the todo list manager."""
    # Initialize TodoManager
    manager = TodoManager()

    # Display welcome message
    display_welcome()

    # Main application loop
    while True:
        # Display menu
        display_menu()

        # Get user choice
        choice_str = input().strip()

        # Validate choice
        valid, choice, error_msg = validate_menu_choice(choice_str)
        if not valid:
            display_error(error_msg)
            continue

        # Handle exit
        if choice == 7:
            display_goodbye()
            break

        # Dispatch to appropriate handler
        if choice == 1:
            handle_add_task(manager)
        elif choice == 2:
            handle_view_tasks(manager)
        elif choice == 3:
            handle_update_task(manager)
        elif choice == 4:
            handle_delete_task(manager)
        elif choice == 5:
            handle_mark_complete(manager)
        elif choice == 6:
            handle_mark_incomplete(manager)


if __name__ == "__main__":
    main()
