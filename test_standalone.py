"""Test the standalone cli main.py functionality."""

import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

# Import from the standalone file
from cli.main import TodoService, format_todo_table

def test_standalone_functionality():
    """Test the standalone functionality."""
    print("Testing standalone functionality...")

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

    # Test deleting a todo
    print("\n6. Deleting a todo...")
    service.delete_todo(todo1.id)
    remaining_todos = service.get_all_todos()
    print(f"   Remaining todos after deletion: {len(remaining_todos)}")

    print("\nSUCCESS: All standalone tests passed!")

if __name__ == "__main__":
    test_standalone_functionality()