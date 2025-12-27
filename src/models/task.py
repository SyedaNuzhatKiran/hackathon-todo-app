"""Task data model.

This module defines the Task dataclass representing a single todo item.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a todo task.

    Attributes:
        id: Unique positive integer identifier (auto-generated)
        description: Human-readable task description (1-500 characters)
        is_complete: Boolean flag indicating completion status
        created_at: Timestamp of task creation (auto-set)
    """

    id: int
    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate field constraints after initialization.

        Raises:
            ValueError: If ID is not positive or description is invalid
            TypeError: If field types are incorrect
        """
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {self.id}")

        if not isinstance(self.description, str):
            raise TypeError(
                f"Task description must be a string, got {type(self.description)}"
            )

        description_stripped = self.description.strip()
        if not description_stripped:
            raise ValueError("Task description cannot be empty")

        if len(self.description) > 500:
            raise ValueError(
                f"Task description too long ({len(self.description)} chars, max 500)"
            )

        if not isinstance(self.is_complete, bool):
            raise TypeError(
                f"Task is_complete must be boolean, got {type(self.is_complete)}"
            )

    def __str__(self) -> str:
        """Human-readable string representation for display.

        Returns:
            Formatted string with completion symbol, ID, and description
        """
        status = "✓" if self.is_complete else " "
        return f"[{status}] {self.id}. {self.description}"

    def __repr__(self) -> str:
        """Developer-friendly representation for debugging.

        Returns:
            String representation with key attributes
        """
        desc_preview = (
            self.description[:30] + "..."
            if len(self.description) > 30
            else self.description
        )
        return f"Task(id={self.id}, description='{desc_preview}', is_complete={self.is_complete})"
