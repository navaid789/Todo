"""
Task model for the todo application.
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Task:
    """
    Represents a task in the todo application.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required, 1-200 characters)
        description: Description of the task (optional, 0-1000 characters)
        completed: Status of the task (True for complete, False for incomplete)
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last updated
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False
    created_at: datetime = None
    updated_at: datetime = None

    def __post_init__(self):
        """Validate the task after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()

        # Validate title
        if not isinstance(self.title, str) or len(self.title.strip()) == 0:
            raise ValueError("Title must be a non-empty string")

        if len(self.title) > 200:
            raise ValueError("Title must be 200 characters or less")

        # Validate description
        if self.description is None:
            self.description = ""

        if not isinstance(self.description, str):
            raise ValueError("Description must be a string")

        if len(self.description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

    def toggle_status(self) -> None:
        """Toggle the completed status of the task."""
        self.completed = not self.completed
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update the task with new title and/or description."""
        if title is not None:
            if not isinstance(title, str) or len(title.strip()) == 0:
                raise ValueError("Title must be a non-empty string")

            if len(title) > 200:
                raise ValueError("Title must be 200 characters or less")

            self.title = title

        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Description must be a string")

            if len(description) > 1000:
                raise ValueError("Description must be 1000 characters or less")

            self.description = description

        self.updated_at = datetime.now()

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "[X]" if self.completed else "[ ]"
        title_preview = self.title[:50] + "..." if len(self.title) > 50 else self.title
        desc_preview = self.description[:30] + "..." if self.description and len(self.description) > 30 else self.description
        return f"{status} [{self.id}] {title_preview} - {desc_preview if desc_preview else 'No description'}"