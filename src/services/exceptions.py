"""Custom exceptions for the todo application."""


class TodoNotFoundError(Exception):
    """Raised when a requested todo is not found."""

    def __init__(self, todo_id: int):
        """
        Initialize the exception.

        Args:
            todo_id: The ID of the todo that was not found
        """
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class ValidationError(Exception):
    """Raised when validation fails for a field."""

    def __init__(self, field: str, message: str):
        """
        Initialize the exception.

        Args:
            field: The field that failed validation
            message: The validation error message
        """
        self.field = field
        self.message = message
        super().__init__(f"Validation error in {field}: {message}")