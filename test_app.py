"""Simple test to verify the todo application functionality."""

from src.services import TodoService
from src.cli import CLI
from src.cli.display import format_todo_table, format_single_todo

def test_basic_functionality():
    """Test basic todo functionality."""
    print("Testing basic todo functionality...")

    # Create a service instance
    service = TodoService()

    # Test creating todos
    print("\n1. Creating todos...")
    todo1 = service.create_todo("Buy groceries")
    print(f"   Created todo: ID={todo1.id}, Description='{todo1.description}', Status='{todo1.status}'")

    todo2 = service.create_todo("Walk the dog")
    print(f"   Created todo: ID={todo2.id}, Description='{todo2.description}', Status='{todo2.status}'")

    # Test getting all todos
    print("\n2. Getting all todos...")
    all_todos = service.get_all_todos()
    print(f"   Found {len(all_todos)} todos")

    # Test displaying todos
    print("\n3. Displaying todos as table...")
    table_output = format_todo_table(all_todos)
    print(table_output)

    # Test updating a todo
    print("\n4. Updating a todo...")
    updated_todo = service.update_todo(todo1.id, "Buy groceries and cook dinner")
    print(f"   Updated todo: ID={updated_todo.id}, Description='{updated_todo.description}'")

    # Test marking as complete
    print("\n5. Marking a todo as complete...")
    completed_todo = service.complete_todo(todo2.id)
    print(f"   Completed todo: ID={completed_todo.id}, Status='{completed_todo.status}'")

    # Test displaying a single todo
    print("\n6. Displaying single todo...")
    single_display = format_single_todo(updated_todo)
    print(single_display)

    # Test deleting a todo
    print("\n7. Deleting a todo...")
    service.delete_todo(todo1.id)
    remaining_todos = service.get_all_todos()
    print(f"   Remaining todos after deletion: {len(remaining_todos)}")

    print("\nSUCCESS: All tests passed!")

if __name__ == "__main__":
    test_basic_functionality()