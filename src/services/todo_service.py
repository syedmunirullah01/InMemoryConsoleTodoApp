"""Service layer for todo operations."""

from typing import Dict, List

from src.models import Todo, TodoStatus
from .exceptions import TodoNotFoundError, ValidationError


class TodoService:
    """Service class for managing todos."""

    def __init__(self):
        """Initialize the service with an empty todos dictionary and next ID counter."""
        self._todos: Dict[int, Todo] = {}
        self._next_id = 1

    def create_todo(self, description: str) -> Todo:
        """
        Create a new todo with the given description.

        Args:
            description: Description of the new todo

        Returns:
            Todo: The newly created todo

        Raises:
            ValidationError: If the description is empty
        """
        if not description.strip():
            raise ValidationError("description", "Description cannot be empty")

        todo = Todo.create(self._next_id, description.strip())
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos sorted by ID.

        Returns:
            List[Todo]: List of all todos sorted by ID
        """
        return sorted(list(self._todos.values()), key=lambda t: t.id)

    def complete_todo(self, todo_id: int) -> Todo:
        """
        Mark a todo as complete.

        Args:
            todo_id: ID of the todo to mark complete

        Returns:
            Todo: The updated todo

        Raises:
            TodoNotFoundError: If the todo with the given ID is not found
        """
        if todo_id not in self._todos:
            raise TodoNotFoundError(todo_id)

        todo = self._todos[todo_id]
        todo.mark_complete()
        return todo

    def update_todo(self, todo_id: int, new_description: str) -> Todo:
        """
        Update a todo's description.

        Args:
            todo_id: ID of the todo to update
            new_description: New description for the todo

        Returns:
            Todo: The updated todo

        Raises:
            TodoNotFoundError: If the todo with the given ID is not found
            ValidationError: If the new description is empty
        """
        if not new_description.strip():
            raise ValidationError("description", "Description cannot be empty")

        if todo_id not in self._todos:
            raise TodoNotFoundError(todo_id)

        todo = self._todos[todo_id]
        todo.update_description(new_description)
        return todo

    def delete_todo(self, todo_id: int) -> None:
        """
        Delete a todo.

        Args:
            todo_id: ID of the todo to delete

        Raises:
            TodoNotFoundError: If the todo with the given ID is not found
        """
        if todo_id not in self._todos:
            raise TodoNotFoundError(todo_id)

        del self._todos[todo_id]