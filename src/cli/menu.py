"""Menu display functions for the CLI.

This module provides all display functions for the console interface.
"""

from models.task import Task
from config.constants import (
    MENU_OPTIONS,
    SYMBOL_SUCCESS,
    SYMBOL_ERROR,
    SYMBOL_COMPLETE,
    SYMBOL_INCOMPLETE,
    EMPTY_LIST_MESSAGE,
    WELCOME_BANNER,
    GOODBYE_MESSAGE,
    MENU_HEADER,
    MENU_FOOTER,
)


def display_welcome() -> None:
    """Display welcome banner on application startup."""
    print(WELCOME_BANNER)


def display_goodbye() -> None:
    """Display goodbye message on application exit."""
    print(GOODBYE_MESSAGE)


def display_menu() -> None:
    """Display the main menu with numbered options."""
    print(MENU_HEADER)
    for option_num, option_text in MENU_OPTIONS.items():
        print(f"{option_num}. {option_text}")
    print(MENU_FOOTER, end="")


def display_success(message: str) -> None:
    """Display a success message with checkmark symbol.

    Args:
        message: Success message to display
    """
    print(f"\n{SYMBOL_SUCCESS} {message}\n")


def display_error(message: str) -> None:
    """Display an error message with X symbol.

    Args:
        message: Error message to display
    """
    print(f"\n{SYMBOL_ERROR} Error: {message}\n")


def display_task_list(tasks: list[Task]) -> None:
    """Display all tasks in a formatted table.

    Args:
        tasks: List of Task objects to display
    """
    print("\n" + "=" * 70)
    print(" " * 25 + "YOUR TASKS")
    print("=" * 70)
    print()
    print(f"{'ID':<4} | {'Status':<12} | {'Description':<50}")
    print("-" * 4 + "|" + "-" * 14 + "|" + "-" * 52)

    # Count complete and incomplete
    complete_count = sum(1 for task in tasks if task.is_complete)
    incomplete_count = len(tasks) - complete_count

    for task in tasks:
        # Determine status display
        if task.is_complete:
            status_text = f"Complete    {SYMBOL_COMPLETE}"
        else:
            status_text = "Incomplete  "

        # Truncate description if too long
        description = task.description
        if len(description) > 50:
            description = description[:47] + "..."

        print(f"{task.id:<4} | {status_text} | {description:<50}")

    print()
    print("=" * 70)
    print(
        f"Total tasks: {len(tasks)} ({complete_count} complete, {incomplete_count} incomplete)"
    )
    print("=" * 70)
    print()


def display_empty_list() -> None:
    """Display message when task list is empty."""
    print("\n" + "=" * 70)
    print(" " * 25 + "YOUR TASKS")
    print("=" * 70)
    print()
    print(EMPTY_LIST_MESSAGE)
    print()
    print("=" * 70)
    print()
