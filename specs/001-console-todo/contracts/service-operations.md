# Service Operations Contract: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo
**Date**: 2026-02-05
**Version**: 1.0.0

## Overview

This document defines the contract for all todo service operations. Each operation specifies:
- Input parameters with types and validation
- Output/return values
- Error conditions and exceptions
- CLI command mapping
- Future API endpoint mapping (Phase II)
- AI tool mapping (Phase III)

## Operations

### 1. Create Todo

**Operation**: `create_todo(description: str) -> Todo`

**Purpose**: Create a new todo item with the given description.

**Input**:
- `description` (str): Task description text
  - Validation: Non-empty after stripping whitespace
  - Min length: 1 character (after strip)
  - Max length: Unrestricted (recommend <1000 for display)

**Output**:
- Returns: `Todo` object with:
  - Auto-assigned ID
  - Status = "pending"
  - created_at = current UTC time
  - updated_at = current UTC time
  - completed_at = None

**Errors**:
- `ValidationError`: If description is empty or whitespace-only
  - Message: "Description cannot be empty"

**CLI Mapping**:
- Menu option: 1
- Prompt: "Enter todo description: "
- Success message: "Todo #{id} created: {description}"

**Phase II API Mapping**:
- Endpoint: `POST /todos`
- Request body: `{"description": "string"}`
- Response: `201 Created` with Todo JSON
- Error: `400 Bad Request` if validation fails

**Phase III AI Tool Mapping**:
```json
{
  "name": "create_todo",
  "description": "Create a new todo task",
  "input_schema": {
    "type": "object",
    "properties": {
      "description": {"type": "string", "minLength": 1}
    },
    "required": ["description"]
  }
}
```

**Example**:
```python
todo = service.create_todo("Buy groceries")
# Returns: Todo(id=1, description="Buy groceries", status="pending", ...)
```

---

### 2. Get All Todos

**Operation**: `get_all_todos() -> list[Todo]`

**Purpose**: Retrieve all todos in creation order.

**Input**: None

**Output**:
- Returns: List of `Todo` objects sorted by ID ascending
- Empty list if no todos exist

**Errors**: None (empty list is valid)

**CLI Mapping**:
- Menu option: 2
- Display: Table format with all todo fields
- Empty message: "No todos found. Add your first todo!"

**Phase II API Mapping**:
- Endpoint: `GET /todos`
- Query params: None (Phase I; future: `?status=pending`)
- Response: `200 OK` with array of Todo JSON

**Phase III AI Tool Mapping**:
```json
{
  "name": "list_todos",
  "description": "Get all todo tasks",
  "input_schema": {"type": "object", "properties": {}}
}
```

**Example**:
```python
todos = service.get_all_todos()
# Returns: [Todo(id=1, ...), Todo(id=2, ...), ...]
```

---

### 3. Get Todo by ID

**Operation**: `get_todo_by_id(todo_id: int) -> Todo`

**Purpose**: Retrieve a specific todo by its ID.

**Input**:
- `todo_id` (int): Unique todo identifier
  - Validation: Must be positive integer

**Output**:
- Returns: `Todo` object with matching ID

**Errors**:
- `TodoNotFoundError`: If no todo exists with given ID
  - Message: "Todo with ID {id} not found"

**CLI Mapping**:
- Used internally by update/complete/delete operations
- Display: Single todo detail format

**Phase II API Mapping**:
- Endpoint: `GET /todos/{id}`
- Response: `200 OK` with Todo JSON
- Error: `404 Not Found` if todo doesn't exist

**Phase III AI Tool Mapping**:
```json
{
  "name": "get_todo",
  "description": "Get a specific todo by ID",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {"type": "integer", "minimum": 1}
    },
    "required": ["todo_id"]
  }
}
```

**Example**:
```python
todo = service.get_todo_by_id(1)
# Returns: Todo(id=1, description="Buy groceries", ...)
# Raises: TodoNotFoundError if ID 1 doesn't exist
```

---

### 4. Update Todo Description

**Operation**: `update_todo(todo_id: int, new_description: str) -> Todo`

**Purpose**: Update the description of an existing todo.

**Input**:
- `todo_id` (int): ID of todo to update
  - Validation: Must exist in storage
- `new_description` (str): New task description
  - Validation: Non-empty after stripping whitespace

**Output**:
- Returns: Updated `Todo` object with:
  - description = new_description (stripped)
  - updated_at = current UTC time
  - All other fields unchanged

**Errors**:
- `TodoNotFoundError`: If todo_id doesn't exist
- `ValidationError`: If new_description is empty
  - Message: "Description cannot be empty"

**CLI Mapping**:
- Menu option: 3
- Prompts: "Enter todo ID: " → "Enter new description: "
- Success message: "Todo #{id} updated"

**Phase II API Mapping**:
- Endpoint: `PUT /todos/{id}` or `PATCH /todos/{id}`
- Request body: `{"description": "string"}`
- Response: `200 OK` with updated Todo JSON
- Errors: `404 Not Found`, `400 Bad Request`

**Phase III AI Tool Mapping**:
```json
{
  "name": "update_todo",
  "description": "Update a todo's description",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {"type": "integer", "minimum": 1},
      "new_description": {"type": "string", "minLength": 1}
    },
    "required": ["todo_id", "new_description"]
  }
}
```

**Example**:
```python
todo = service.update_todo(1, "Buy groceries and milk")
# Returns: Todo(id=1, description="Buy groceries and milk", updated_at=now, ...)
```

---

### 5. Mark Todo Complete

**Operation**: `complete_todo(todo_id: int) -> Todo`

**Purpose**: Mark a todo as complete.

**Input**:
- `todo_id` (int): ID of todo to mark complete
  - Validation: Must exist in storage

**Output**:
- Returns: Updated `Todo` object with:
  - status = "complete"
  - completed_at = current UTC time (if was pending)
  - updated_at = current UTC time (if was pending)
  - No changes if already complete (idempotent)

**Errors**:
- `TodoNotFoundError`: If todo_id doesn't exist

**CLI Mapping**:
- Menu option: 4
- Prompt: "Enter todo ID to mark complete: "
- Success message: "Todo #{id} marked as complete"
- Info message: "Todo #{id} is already complete" (if idempotent case)

**Phase II API Mapping**:
- Endpoint: `PATCH /todos/{id}/complete` or `PUT /todos/{id}/status`
- Request body: None or `{"status": "complete"}`
- Response: `200 OK` with updated Todo JSON
- Error: `404 Not Found`

**Phase III AI Tool Mapping**:
```json
{
  "name": "complete_todo",
  "description": "Mark a todo as complete",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {"type": "integer", "minimum": 1}
    },
    "required": ["todo_id"]
  }
}
```

**Example**:
```python
todo = service.complete_todo(1)
# Returns: Todo(id=1, status="complete", completed_at=now, ...)
# Idempotent: Calling again returns same result
```

---

### 6. Delete Todo

**Operation**: `delete_todo(todo_id: int) -> None`

**Purpose**: Permanently remove a todo from storage.

**Input**:
- `todo_id` (int): ID of todo to delete
  - Validation: Must exist in storage

**Output**:
- Returns: None (void operation)
- Side effect: Todo removed from storage, ID not reused

**Errors**:
- `TodoNotFoundError`: If todo_id doesn't exist

**CLI Mapping**:
- Menu option: 5
- Prompt: "Enter todo ID to delete: "
- Success message: "Todo #{id} deleted"

**Phase II API Mapping**:
- Endpoint: `DELETE /todos/{id}`
- Request body: None
- Response: `204 No Content`
- Error: `404 Not Found`

**Phase III AI Tool Mapping**:
```json
{
  "name": "delete_todo",
  "description": "Delete a todo task",
  "input_schema": {
    "type": "object",
    "properties": {
      "todo_id": {"type": "integer", "minimum": 1}
    },
    "required": ["todo_id"]
  }
}
```

**Example**:
```python
service.delete_todo(1)
# Returns: None
# Raises: TodoNotFoundError if ID 1 doesn't exist
```

---

## Exception Types

### TodoNotFoundError

**Inherits**: `Exception`

**Purpose**: Raised when an operation references a non-existent todo ID.

**Attributes**:
- `todo_id` (int): The ID that was not found

**Message Format**: `"Todo with ID {todo_id} not found"`

**CLI Handling**: Display error message, return to menu

**API Handling**: Return 404 Not Found with error JSON

---

### ValidationError

**Inherits**: `Exception`

**Purpose**: Raised when input validation fails.

**Attributes**:
- `field` (str): Name of invalid field ("description")
- `message` (str): Human-readable error description

**Message Format**: Varies by validation rule

**CLI Handling**: Display error message, re-prompt for input

**API Handling**: Return 400 Bad Request with error JSON

---

## Service State

### TodoService Class

**State Management**:
```python
class TodoService:
    _todos: dict[int, Todo]        # Storage: ID → Todo
    _next_id: int                   # ID counter, starts at 1
```

**Initialization**:
```python
def __init__(self):
    self._todos = {}
    self._next_id = 1
```

**State Invariants**:
- IDs are sequential (1, 2, 3, ...) but may have gaps after deletion
- `_next_id` only increments, never decrements
- All todos in `_todos` have unique IDs
- No todo has ID ≥ `_next_id`

---

## CLI Command Flow

### Menu Structure

```
=== Todo Application ===
1. Add Todo
2. List Todos
3. Update Todo
4. Mark Todo Complete
5. Delete Todo
6. Exit

Enter your choice (1-6):
```

### Command Execution Flow

1. Display menu
2. Read user choice (1-6)
3. Validate choice (must be 1-6)
4. Route to operation handler:
   - 1 → create_todo flow
   - 2 → get_all_todos flow
   - 3 → update_todo flow
   - 4 → complete_todo flow
   - 5 → delete_todo flow
   - 6 → exit application
5. Execute operation (call service method)
6. Handle errors (catch exceptions, display messages)
7. Display result (success message or error)
8. Return to menu (loop unless choice = 6)

### Error Handling Pattern

```python
try:
    result = service.operation(...)
    display_success(result)
except TodoNotFoundError as e:
    display_error(str(e))
except ValidationError as e:
    display_error(str(e))
except Exception as e:
    display_error(f"Unexpected error: {e}")
```

---

## Testing Contracts

### Unit Test Coverage (Per Operation)

For each operation, tests must verify:

1. **Happy Path**: Valid inputs produce expected outputs
2. **Validation**: Invalid inputs raise appropriate exceptions
3. **State Changes**: Storage state updated correctly
4. **Idempotency**: Repeated operations behave correctly (where applicable)
5. **Edge Cases**: Boundary conditions handled (empty lists, max IDs, etc.)

### Integration Test Coverage

End-to-end scenarios from spec acceptance criteria:

1. Create + List (User Story 1, Scenario 1-2)
2. Create + Complete + List (User Story 2, Scenario 1)
3. Create + Update + List (User Story 3, Scenario 1)
4. Create + Delete + List (User Story 4, Scenario 1)
5. Error handling for invalid IDs (User Story 2-4, Scenario 3)

---

## Phase Evolution

### Phase I → Phase II Migration

**Service Layer Changes**:
- Replace `self._todos: dict` with `session: Session` (SQLAlchemy)
- Replace dict operations with ORM queries:
  - `self._todos[id]` → `session.get(Todo, id)`
  - `list(self._todos.values())` → `session.query(Todo).all()`
  - `del self._todos[id]` → `session.delete(todo)`
- Add `session.commit()` after mutations
- **No changes to method signatures or return types**

### Phase II → Phase III Migration

**Service to Tool Wrapping**:
```python
# Phase II Service
class TodoService:
    def create_todo(self, description: str) -> Todo: ...

# Phase III Tool Wrapper
@tool
def create_todo_tool(description: str) -> dict:
    todo = service.create_todo(description)
    return todo.model_dump()  # Serialize for AI
```

---

## References

- Feature Specification: `specs/001-console-todo/spec.md`
- Data Model: `specs/001-console-todo/data-model.md`
- Research: `specs/001-console-todo/research.md`
- OpenAPI Specification: https://swagger.io/specification/ (Phase II)
- Tool Use API: https://docs.anthropic.com/claude/docs/tool-use (Phase III)
