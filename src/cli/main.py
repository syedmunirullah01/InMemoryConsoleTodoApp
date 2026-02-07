"""Standalone main entry point for the todo application."""

from datetime import datetime, timezone
from dataclasses import dataclass
from typing import Literal, Optional, Dict, List
import sys


# Type alias for todo status
TodoStatus = Literal["pending", "complete"]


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


def format_todo_table(todos: List[Todo]) -> str:
    """
    Format a list of todos as a table.

    Args:
        todos: List of Todo objects to format

    Returns:
        str: Formatted table string
    """
    if not todos:
        return "No todos found."

    # Table headers
    headers = ["ID", "Description", "Status", "Created", "Updated", "Completed"]
    col_widths = [4, 30, 8, 20, 20, 20]

    # Create header row
    header_row = " | ".join(f"{header:<{width}}" for header, width in zip(headers, col_widths))
    separator = "-+-".join("-" * width for width in col_widths)

    # Create data rows
    rows = [header_row, separator]
    for todo in todos:
        description = todo.description[:47] + "..." if len(todo.description) > 50 else todo.description
        created_str = todo.created_at.strftime("%Y-%m-%d %H:%M:%S")
        updated_str = todo.updated_at.strftime("%Y-%m-%d %H:%M:%S")
        completed_str = (
            todo.completed_at.strftime("%Y-%m-%d %H:%M:%S") if todo.completed_at else ""
        )

        row_data = [
            str(todo.id),
            description,
            todo.status,
            created_str,
            updated_str,
            completed_str,
        ]
        row = " | ".join(f"{data:<{width}}" for data, width in zip(row_data, col_widths))
        rows.append(row)

    return "\n".join(rows)


def format_single_todo(todo: Todo) -> str:
    """
    Format a single todo as a detailed string.

    Args:
        todo: Todo object to format

    Returns:
        str: Formatted detailed string
    """
    completed_str = (
        todo.completed_at.strftime("%Y-%m-%d %H:%M:%S") if todo.completed_at else "Not completed"
    )
    return f"""
Todo Details:
  ID: {todo.id}
  Description: {todo.description}
  Status: {todo.status}
  Created: {todo.created_at.strftime("%Y-%m-%d %H:%M:%S")}
  Updated: {todo.updated_at.strftime("%Y-%m-%d %H:%M:%S")}
  Completed: {completed_str}
    """.strip()


class CLI:
    """Console interface for interacting with the todo service."""

    def __init__(self, service: TodoService):
        """
        Initialize the CLI with a todo service.

        Args:
            service: TodoService instance to interact with
        """
        self.service = service

    def show_menu(self) -> None:
        """Display the main menu options."""
        print("\n--- Todo Application ---")
        print("1. Add Todo")
        print("2. List Todos")
        print("3. Update Todo")
        print("4. Mark Todo Complete")
        print("5. Delete Todo")
        print("6. Exit")
        print("------------------------")

    def _add_todo_flow(self) -> None:
        """Handle the flow for adding a new todo."""
        try:
            description = input("Enter todo description: ").strip()
            todo = self.service.create_todo(description)
            print(f"Added todo: '{todo.description}' with ID {todo.id}")
        except Exception as e:
            print(f"Error adding todo: {e}")

    def _list_todos_flow(self) -> None:
        """Handle the flow for listing all todos."""
        try:
            todos = self.service.get_all_todos()
            if not todos:
                print("No todos found.")
            else:
                print(format_todo_table(todos))
        except Exception as e:
            print(f"Error listing todos: {e}")

    def _complete_todo_flow(self) -> None:
        """Handle the flow for marking a todo as complete."""
        try:
            todo_id_input = input("Enter todo ID to mark complete: ").strip()
            todo_id = int(todo_id_input)
            todo = self.service.complete_todo(todo_id)
            print(f"Marked todo {todo.id} as complete: '{todo.description}'")
        except ValueError:
            print("Invalid ID. Please enter a number.")
        except Exception as e:
            print(f"Error marking todo complete: {e}")

    def _update_todo_flow(self) -> None:
        """Handle the flow for updating a todo description."""
        try:
            todo_id_input = input("Enter todo ID to update: ").strip()
            todo_id = int(todo_id_input)
            new_description = input("Enter new description: ").strip()
            todo = self.service.update_todo(todo_id, new_description)
            print(f"Updated todo {todo.id}: '{todo.description}'")
        except ValueError:
            print("Invalid ID. Please enter a number.")
        except Exception as e:
            print(f"Error updating todo: {e}")

    def _delete_todo_flow(self) -> None:
        """Handle the flow for deleting a todo."""
        try:
            todo_id_input = input("Enter todo ID to delete: ").strip()
            todo_id = int(todo_id_input)
            self.service.delete_todo(todo_id)
            print(f"Deleted todo with ID {todo_id}")
        except ValueError:
            print("Invalid ID. Please enter a number.")
        except Exception as e:
            print(f"Error deleting todo: {e}")

    def run(self) -> None:
        """Run the main application loop."""
        while True:
            self.show_menu()
            choice = input("Choose an option (1-6): ").strip()

            if choice == "1":
                self._add_todo_flow()
            elif choice == "2":
                self._list_todos_flow()
            elif choice == "3":
                self._update_todo_flow()
            elif choice == "4":
                self._complete_todo_flow()
            elif choice == "5":
                self._delete_todo_flow()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please choose 1-6.")


def main():
    """Main function to run the todo application."""
    service = TodoService()
    cli = CLI(service)

    try:
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()