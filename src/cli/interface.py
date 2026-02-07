# """Console interface for the todo application."""

# from typing import TYPE_CHECKING

# if TYPE_CHECKING:
#     from src.services import TodoService

# from .display import format_todo_table


# class CLI:
#     """Console interface for interacting with the todo service."""

#     def __init__(self, service: "TodoService"):
#         """
#         Initialize the CLI with a todo service.

#         Args:
#             service: TodoService instance to interact with
#         """
#         self.service = service

#     def show_menu(self) -> None:
#         """Display the main menu options."""
#         print("\n--- Todo Application ---")
#         print("1. Add Todo")
#         print("2. List Todos")
#         print("3. Update Todo")
#         print("4. Mark Todo Complete")
#         print("5. Delete Todo")
#         print("6. Exit")
#         print("------------------------")

#     def _add_todo_flow(self) -> None:
#         """Handle the flow for adding a new todo."""
#         try:
#             description = input("Enter todo description: ").strip()
#             todo = self.service.create_todo(description)
#             print(f"Added todo: '{todo.description}' with ID {todo.id}")
#         except Exception as e:
#             print(f"Error adding todo: {e}")

#     def _list_todos_flow(self) -> None:
#         """Handle the flow for listing all todos."""
#         try:
#             todos = self.service.get_all_todos()
#             if not todos:
#                 print("No todos found.")
#             else:
#                 print(format_todo_table(todos))
#         except Exception as e:
#             print(f"Error listing todos: {e}")

#     def _complete_todo_flow(self) -> None:
#         """Handle the flow for marking a todo as complete."""
#         try:
#             todo_id_input = input("Enter todo ID to mark complete: ").strip()
#             todo_id = int(todo_id_input)
#             todo = self.service.complete_todo(todo_id)
#             print(f"Marked todo {todo.id} as complete: '{todo.description}'")
#         except ValueError:
#             print("Invalid ID. Please enter a number.")
#         except Exception as e:
#             print(f"Error marking todo complete: {e}")

#     def _update_todo_flow(self) -> None:
#         """Handle the flow for updating a todo description."""
#         try:
#             todo_id_input = input("Enter todo ID to update: ").strip()
#             todo_id = int(todo_id_input)
#             new_description = input("Enter new description: ").strip()
#             todo = self.service.update_todo(todo_id, new_description)
#             print(f"Updated todo {todo.id}: '{todo.description}'")
#         except ValueError:
#             print("Invalid ID. Please enter a number.")
#         except Exception as e:
#             print(f"Error updating todo: {e}")

#     def _delete_todo_flow(self) -> None:
#         """Handle the flow for deleting a todo."""
#         try:
#             todo_id_input = input("Enter todo ID to delete: ").strip()
#             todo_id = int(todo_id_input)
#             self.service.delete_todo(todo_id)
#             print(f"Deleted todo with ID {todo_id}")
#         except ValueError:
#             print("Invalid ID. Please enter a number.")
#         except Exception as e:
#             print(f"Error deleting todo: {e}")

#     def run(self) -> None:
#         """Run the main application loop."""
#         while True:
#             self.show_menu()
#             choice = input("Choose an option (1-6): ").strip()

#             if choice == "1":
#                 self._add_todo_flow()
#             elif choice == "2":
#                 self._list_todos_flow()
#             elif choice == "3":
#                 self._update_todo_flow()
#             elif choice == "4":
#                 self._complete_todo_flow()
#             elif choice == "5":
#                 self._delete_todo_flow()
#             elif choice == "6":
#                 print("Goodbye!")
#                 break
#             else:
#                 print("Invalid option. Please choose 1-6.")