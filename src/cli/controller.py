"""Controller functions for input handling and validation.

This module provides input validation functions and operation handlers.
"""

from services.todo_manager import TodoManager
from cli.menu import display_success, display_error, display_task_list, display_empty_list
from config.constants import MAX_DESCRIPTION_LENGTH


def validate_menu_choice(input_str: str) -> tuple[bool, int, str]:
    """Validate menu choice input.

    Args:
        input_str: Raw user input string

    Returns:
        Tuple of (valid, choice, error_message) where:
        - valid: True if input is valid, False otherwise
        - choice: Integer choice if valid, 0 otherwise
        - error_message: Empty string if valid, error description otherwise
    """
    if not input_str.isdigit():
        return (False, 0, "Invalid input. Please enter a number.")

    choice = int(input_str)
    if choice < 1 or choice > 7:
        return (False, 0, "Invalid choice. Please select 1-7.")

    return (True, choice, "")


def validate_task_id(input_str: str) -> tuple[bool, int, str]:
    """Validate task ID input.

    Args:
        input_str: Raw user input string

    Returns:
        Tuple of (valid, task_id, error_message) where:
        - valid: True if input is valid, False otherwise
        - task_id: Integer ID if valid, 0 otherwise
        - error_message: Empty string if valid, error description otherwise
    """
    if not input_str.isdigit():
        return (False, 0, "Invalid ID. Please enter a number.")

    return (True, int(input_str), "")


def validate_description(desc: str) -> tuple[bool, str]:
    """Validate task description.

    Args:
        desc: Task description string

    Returns:
        Tuple of (valid, error_message) where:
        - valid: True if description is valid, False otherwise
        - error_message: Empty string if valid, error description otherwise
    """
    if not desc or desc.strip() == "":
        return (False, "Task description cannot be empty")

    if len(desc) > MAX_DESCRIPTION_LENGTH:
        return (
            False,
            f"Task description too long ({len(desc)} chars, max {MAX_DESCRIPTION_LENGTH})",
        )

    return (True, "")


def handle_add_task(manager: TodoManager) -> None:
    """Handle the Add Task operation.

    Args:
        manager: TodoManager instance
    """
    description = input("Enter task description: ")

    # Validate description
    valid, error_msg = validate_description(description)
    if not valid:
        display_error(error_msg)
        return

    # Call service
    success, message, task = manager.add_task(description)

    # Display result
    if success:
        display_success(message)
    else:
        display_error(message)


def handle_view_tasks(manager: TodoManager) -> None:
    """Handle the View Tasks operation.

    Args:
        manager: TodoManager instance
    """
    success, _, tasks = manager.get_all_tasks()

    if len(tasks) == 0:
        display_empty_list()
    else:
        display_task_list(tasks)


def handle_update_task(manager: TodoManager) -> None:
    """Handle the Update Task operation.

    Args:
        manager: TodoManager instance
    """
    task_id_str = input("Enter task ID: ")

    # Validate ID format
    valid, task_id, error_msg = validate_task_id(task_id_str)
    if not valid:
        display_error(error_msg)
        return

    new_description = input("Enter new description: ")

    # Validate description
    valid, error_msg = validate_description(new_description)
    if not valid:
        display_error(error_msg)
        return

    # Call service
    success, message, task = manager.update_task(task_id, new_description)

    # Display result
    if success:
        display_success(message)
    else:
        display_error(message)


def handle_delete_task(manager: TodoManager) -> None:
    """Handle the Delete Task operation.

    Args:
        manager: TodoManager instance
    """
    task_id_str = input("Enter task ID: ")

    # Validate ID format
    valid, task_id, error_msg = validate_task_id(task_id_str)
    if not valid:
        display_error(error_msg)
        return

    # Call service
    success, message, _ = manager.delete_task(task_id)

    # Display result
    if success:
        display_success(message)
    else:
        display_error(message)


def handle_mark_complete(manager: TodoManager) -> None:
    """Handle the Mark Task Complete operation.

    Args:
        manager: TodoManager instance
    """
    task_id_str = input("Enter task ID: ")

    # Validate ID format
    valid, task_id, error_msg = validate_task_id(task_id_str)
    if not valid:
        display_error(error_msg)
        return

    # Call service
    success, message, task = manager.mark_task_complete(task_id)

    # Display result
    if success:
        display_success(message)
    else:
        display_error(message)


def handle_mark_incomplete(manager: TodoManager) -> None:
    """Handle the Mark Task Incomplete operation.

    Args:
        manager: TodoManager instance
    """
    task_id_str = input("Enter task ID: ")

    # Validate ID format
    valid, task_id, error_msg = validate_task_id(task_id_str)
    if not valid:
        display_error(error_msg)
        return

    # Call service
    success, message, task = manager.mark_task_incomplete(task_id)

    # Display result
    if success:
        display_success(message)
    else:
        display_error(message)
