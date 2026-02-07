from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Literal, Optional

# Type alias for todo status
TodoStatus = Literal["pending", "complete"]


@dataclass
class Todo:
    """Represents a todo item with status and timestamps."""

    id: int
    description: str
    status: TodoStatus
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None

    @staticmethod
    def create(id: int, description: str) -> "Todo":
        """
        Factory method to create a new Todo instance.

        Args:
            id: Unique identifier for the todo
            description: Description of the todo

        Returns:
            Todo: New Todo instance with pending status and current timestamps
        """
        now = datetime.now(timezone.utc)
        return Todo(
            id=id,
            description=description,
            status="pending",
            created_at=now,
            updated_at=now,
            completed_at=None
        )

    def mark_complete(self) -> None:
        """
        Mark the todo as complete, setting the completion timestamp.
        This operation is idempotent - calling it on an already complete todo has no effect.
        """
        if self.status != "complete":
            self.status = "complete"
            self.completed_at = datetime.now(timezone.utc)
            self.updated_at = datetime.now(timezone.utc)

    def update_description(self, new_description: str) -> None:
        """
        Update the todo description and refresh the updated timestamp.

        Args:
            new_description: New description for the todo (will be stripped of whitespace)
        """
        self.description = new_description.strip()
        self.updated_at = datetime.now(timezone.utc)