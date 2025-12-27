"""TodoManager service for business logic.

This module provides the TodoManager class that handles all CRUD operations
for tasks in memory.
"""

from typing import Optional

from models.task import Task


class TodoManager:
    """Manages todo tasks in memory.

    This class provides CRUD operations for tasks with auto-incrementing IDs.
    All operations return tuple of (success: bool, message: str, data: Optional).
    """

    def __init__(self) -> None:
        """Initialize TodoManager with empty task list and ID counter."""
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def _find_task(self, task_id: int) -> Optional[Task]:
        """Find task by ID using linear search.

        Args:
            task_id: The ID of the task to find

        Returns:
            Task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add_task(self, description: str) -> tuple[bool, str, Optional[Task]]:
        """Add a new task with the given description.

        Args:
            description: Task description (1-500 characters)

        Returns:
            Tuple of (success, message, task) where:
            - success: True if task added, False if validation failed
            - message: Success or error message
            - task: Created Task object on success, None on failure
        """
        # Validate description
        if not description or description.strip() == "":
            return (False, "Task description cannot be empty", None)

        if len(description) > 500:
            return (
                False,
                f"Task description too long ({len(description)} chars, max 500)",
                None,
            )

        try:
            # Create task with current ID
            task = Task(id=self.next_id, description=description)

            # Add to list
            self.tasks.append(task)

            # Increment counter for next task
            task_id = self.next_id
            self.next_id += 1

            return (True, f"Task added successfully (ID: {task_id})", task)
        except (ValueError, TypeError) as e:
            return (False, str(e), None)

    def get_all_tasks(self) -> tuple[bool, str, list[Task]]:
        """Get all tasks in the list.

        Returns:
            Tuple of (success, message, tasks) where:
            - success: Always True
            - message: Empty string
            - tasks: List of all Task objects (may be empty)
        """
        return (True, "", self.tasks)

    def update_task(
        self, task_id: int, new_description: str
    ) -> tuple[bool, str, Optional[Task]]:
        """Update a task's description.

        Args:
            task_id: ID of task to update
            new_description: New description (1-500 characters)

        Returns:
            Tuple of (success, message, task) where:
            - success: True if updated, False if not found or validation failed
            - message: Success or error message
            - task: Updated Task object on success, None on failure
        """
        # Find task
        task = self._find_task(task_id)
        if task is None:
            return (False, f"Task ID {task_id} not found", None)

        # Validate new description
        if not new_description or new_description.strip() == "":
            return (False, "Task description cannot be empty", None)

        if len(new_description) > 500:
            return (
                False,
                f"Task description too long ({len(new_description)} chars, max 500)",
                None,
            )

        # Update description (preserves completion status)
        task.description = new_description

        return (True, f"Task {task_id} updated successfully", task)

    def delete_task(self, task_id: int) -> tuple[bool, str, None]:
        """Delete a task by ID.

        Args:
            task_id: ID of task to delete

        Returns:
            Tuple of (success, message, None) where:
            - success: True if deleted, False if not found
            - message: Success or error message
            - None: Always None (no data returned)
        """
        # Find task
        task = self._find_task(task_id)
        if task is None:
            return (False, f"Task ID {task_id} not found", None)

        # Remove from list
        self.tasks.remove(task)

        return (True, f"Task {task_id} deleted successfully", None)

    def mark_task_complete(self, task_id: int) -> tuple[bool, str, Optional[Task]]:
        """Mark a task as complete.

        Args:
            task_id: ID of task to mark complete

        Returns:
            Tuple of (success, message, task) where:
            - success: True if marked, False if not found
            - message: Success or error message
            - task: Updated Task object on success, None on failure
        """
        # Find task
        task = self._find_task(task_id)
        if task is None:
            return (False, f"Task ID {task_id} not found", None)

        # Mark complete (idempotent)
        task.is_complete = True

        return (True, f"Task {task_id} marked complete", task)

    def mark_task_incomplete(self, task_id: int) -> tuple[bool, str, Optional[Task]]:
        """Mark a task as incomplete.

        Args:
            task_id: ID of task to mark incomplete

        Returns:
            Tuple of (success, message, task) where:
            - success: True if marked, False if not found
            - message: Success or error message
            - task: Updated Task object on success, None on failure
        """
        # Find task
        task = self._find_task(task_id)
        if task is None:
            return (False, f"Task ID {task_id} not found", None)

        # Mark incomplete (idempotent)
        task.is_complete = False

        return (True, f"Task {task_id} marked incomplete", task)
