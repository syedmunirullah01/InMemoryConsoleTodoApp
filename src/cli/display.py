# """Display utilities for the todo application."""

# from typing import List
# from ..models import Todo


# def format_todo_table(todos: List[Todo]) -> str:
#     """
#     Format a list of todos as a table.

#     Args:
#         todos: List of Todo objects to format

#     Returns:
#         str: Formatted table string
#     """
#     if not todos:
#         return "No todos found."

#     # Table headers
#     headers = ["ID", "Description", "Status", "Created", "Updated", "Completed"]
#     col_widths = [4, 30, 8, 20, 20, 20]

#     # Create header row
#     header_row = " | ".join(f"{header:<{width}}" for header, width in zip(headers, col_widths))
#     separator = "-+-".join("-" * width for width in col_widths)

#     # Create data rows
#     rows = [header_row, separator]
#     for todo in todos:
#         description = todo.description[:47] + "..." if len(todo.description) > 50 else todo.description
#         created_str = todo.created_at.strftime("%Y-%m-%d %H:%M:%S")
#         updated_str = todo.updated_at.strftime("%Y-%m-%d %H:%M:%S")
#         completed_str = (
#             todo.completed_at.strftime("%Y-%m-%d %H:%M:%S") if todo.completed_at else ""
#         )

#         row_data = [
#             str(todo.id),
#             description,
#             todo.status,
#             created_str,
#             updated_str,
#             completed_str,
#         ]
#         row = " | ".join(f"{data:<{width}}" for data, width in zip(row_data, col_widths))
#         rows.append(row)

#     return "\n".join(rows)


# def format_single_todo(todo: Todo) -> str:
#     """
#     Format a single todo as a detailed string.

#     Args:
#         todo: Todo object to format

#     Returns:
#         str: Formatted detailed string
#     """
#     completed_str = (
#         todo.completed_at.strftime("%Y-%m-%d %H:%M:%S") if todo.completed_at else "Not completed"
#     )
#     return f"""
# Todo Details:
#   ID: {todo.id}
#   Description: {todo.description}
#   Status: {todo.status}
#   Created: {todo.created_at.strftime("%Y-%m-%d %H:%M:%S")}
#   Updated: {todo.updated_at.strftime("%Y-%m-%d %H:%M:%S")}
#   Completed: {completed_str}
#     """.strip()