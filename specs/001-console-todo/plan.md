# Implementation Plan: In-Memory Console Todo Application (Phase I)

**Branch**: `001-console-todo` | **Date**: 2026-02-05 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo/spec.md`

## Summary

Build a clean, extensible Python console todo application with in-memory storage that demonstrates clean architecture principles and serves as the foundation for a five-phase evolution toward a cloud-native system. The application implements full CRUD operations (create, read, update, delete, complete) for todo items through an interactive command-line menu interface.

**Primary Requirement**: Console-based todo management with separation of concerns (models, services, CLI) to enable future evolution to web (Phase II), AI (Phase III), and cloud (Phase IV-V) without refactoring.

**Technical Approach**: Three-layer architecture (Domain → Service → Interface) using Python 3.13 standard library with dataclasses for models, dictionary-based in-memory storage, and menu-driven CLI for user interaction.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (dataclasses, datetime, typing)
**Storage**: In-memory dictionary (dict[int, Todo])
**Testing**: Pytest (optional for Phase I)
**Target Platform**: Cross-platform (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Handle 100+ todos without degradation, <1 second per operation
**Constraints**: No files, no databases, no frameworks, no global mutable state
**Scale/Scope**: Single-user, 5 CRUD operations, ~500 lines of code

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Verify compliance with `.specify/memory/constitution.md`:

- [x] **Simplicity First**: Minimal three-layer architecture, no premature abstractions
- [x] **Separation of Concerns**: Models (Todo), Services (TodoService), CLI (interface) in distinct modules
- [x] **Deterministic Behavior**: No global state; TodoService encapsulates storage and ID counter
- [x] **Testability**: Each layer testable independently; pure functions for business logic
- [x] **Forward Compatibility**: Data model maps to SQLModel; service methods map to FastAPI; operations map to AI tools
- [x] **Clean Code**: Explicit names (create_todo, get_all_todos); docstrings required; type hints throughout
- [x] **No Premature Optimization**: Dictionary storage sufficient; no caching, indexing, or performance tuning

**Phase I Specific Constraints**:
- [x] In-memory storage only (no files, no databases)
- [x] Python standard library only (no third-party packages)
- [x] Console interface only (no web, no GUI)
- [x] No frameworks or external APIs

**Violations**: None. All constitutional principles satisfied.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification
├── research.md          # Phase 0 output (technology decisions)
├── data-model.md        # Phase 1 output (Todo entity design)
├── quickstart.md        # Phase 1 output (user guide)
├── contracts/           # Phase 1 output (service operation contracts)
│   └── service-operations.md
└── checklists/
    └── requirements.md  # Spec validation checklist
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── __init__.py      # Export Todo, TodoStatus
│   └── todo.py          # Todo dataclass, factory methods, state transitions
├── services/
│   ├── __init__.py      # Export TodoService, exceptions
│   ├── todo_service.py  # Business logic (CRUD operations)
│   └── exceptions.py    # TodoNotFoundError, ValidationError
├── cli/
│   ├── __init__.py      # Export CLI class
│   ├── interface.py     # CLI class (menu loop, user input)
│   └── display.py       # Display helpers (format tables, todos)
└── main.py              # Entry point (instantiate TodoService, CLI, run)

tests/                   # Optional for Phase I
├── unit/
│   ├── test_todo_model.py
│   ├── test_todo_service.py
│   └── test_cli_display.py
└── integration/
    └── test_full_workflow.py

pyproject.toml           # UV project configuration
README.md                # Basic usage instructions
```

**Structure Decision**: Single project with src/ layout chosen because:
- Phase I is console-only (no frontend/backend split needed)
- src/ layout is Python packaging best practice
- Clear separation: models (domain) → services (logic) → cli (interface)
- Future Phase II adds `backend/` and `frontend/` as peer directories
- Tests optional but structured for future implementation

## Complexity Tracking

> No constitution violations. This section is empty.

## Phase 0: Research & Technology Selection

**Status**: ✅ Complete

**Output**: [research.md](./research.md)

**Key Decisions**:

1. **Python 3.13**: Latest type hints, dataclasses with slots, match/case for CLI routing
2. **UV Package Manager**: Per specification; handles environment and dependencies
3. **Dictionary Storage**: O(1) operations; insertion-ordered; maps to DB primary keys
4. **Datetime Standard Library**: Timezone-aware UTC timestamps; ISO 8601 formatting
5. **Three-Layer Architecture**: Domain (models) → Service (logic) → Interface (CLI)
6. **TodoService Class**: Encapsulated state (no globals); explicit storage passing
7. **Exception-Based Errors**: TodoNotFoundError, ValidationError; caught at CLI boundary
8. **Menu-Based CLI**: Numbered options (1-6); intuitive for interactive use

**Alternatives Rejected**:
- List storage: O(n) lookup inefficiency
- Unix timestamps: Less readable than datetime
- Global state: Violates constitution
- Command-line args: Less user-friendly than menu
- Single-file script: Violates separation of concerns

## Phase 1: Design & Contracts

**Status**: ✅ Complete

**Outputs**:
- [data-model.md](./data-model.md): Todo entity specification
- [contracts/service-operations.md](./contracts/service-operations.md): Service method contracts
- [quickstart.md](./quickstart.md): User guide and setup instructions

### Data Model Summary

**Todo Entity**:
```python
@dataclass
class Todo:
    id: int                           # Unique, auto-increment from 1
    description: str                  # Non-empty task text
    status: Literal["pending", "complete"]  # Current state
    created_at: datetime              # Immutable creation timestamp (UTC)
    updated_at: datetime              # Last modification timestamp (UTC)
    completed_at: datetime | None     # Completion timestamp (None if pending)
```

**Validation Rules**:
- ID: Positive integer, unique
- Description: Non-empty after strip(), max unrestricted
- Status: "pending" or "complete" only
- Timestamps: Timezone-aware UTC, ISO 8601 format

**State Transitions**:
- New → Pending (status="pending", completed_at=None)
- Pending → Complete (status="complete", completed_at=now())
- Complete → Complete (idempotent, no change)

**Storage Model**:
- Structure: `dict[int, Todo]`
- ID Generation: Counter variable `next_id: int = 1`, increments only
- Operations: All O(1) except list (O(n))

### Service Operations Summary

**Six Core Operations**:

1. **create_todo(description: str) → Todo**
   - Validates non-empty description
   - Assigns auto-increment ID
   - Returns Todo with status="pending"

2. **get_all_todos() → list[Todo]**
   - Returns all todos sorted by ID
   - Empty list if none exist

3. **get_todo_by_id(todo_id: int) → Todo**
   - Returns todo with given ID
   - Raises TodoNotFoundError if missing

4. **update_todo(todo_id: int, new_description: str) → Todo**
   - Updates description, refreshes updated_at
   - Validates non-empty description
   - Raises TodoNotFoundError if missing

5. **complete_todo(todo_id: int) → Todo**
   - Sets status="complete", completed_at=now()
   - Idempotent (no change if already complete)
   - Raises TodoNotFoundError if missing

6. **delete_todo(todo_id: int) → None**
   - Removes todo from storage
   - ID not reused
   - Raises TodoNotFoundError if missing

**Exception Types**:
- `TodoNotFoundError(todo_id: int)`: Non-existent ID referenced
- `ValidationError(field: str, message: str)`: Input validation failed

**CLI Command Mapping**:
1. Add Todo → create_todo
2. List Todos → get_all_todos
3. Update Todo → update_todo
4. Mark Complete → complete_todo
5. Delete Todo → delete_todo
6. Exit → Application terminates

### Architecture Layers

#### Layer 1: Domain (Models)

**Module**: `src/models/todo.py`

**Responsibilities**:
- Define Todo dataclass with all fields
- Provide factory method: `Todo.create(id, description)`
- Implement state transitions: `todo.mark_complete()`
- Implement update logic: `todo.update_description(new_desc)`

**Constraints**:
- No I/O operations
- No business logic (validation done in service)
- Pure data structure with behavior methods

**Phase II Evolution**: Add `SQLModel` inheritance, no other changes

#### Layer 2: Application (Services)

**Module**: `src/services/todo_service.py`

**Responsibilities**:
- Manage in-memory storage (dict + id_counter)
- Implement CRUD operations
- Validate inputs (non-empty descriptions, ID existence)
- Raise exceptions for errors

**State Management**:
```python
class TodoService:
    def __init__(self):
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1
```

**Constraints**:
- No direct user interaction (no print, input)
- No I/O (no file reads/writes)
- Stateless methods (state in instance variables, not globals)

**Phase II Evolution**: Replace dict with SQLAlchemy session, add commits

#### Layer 3: Interface (CLI)

**Module**: `src/cli/interface.py`

**Responsibilities**:
- Display menu and read user input
- Parse and validate input (str→int conversions, range checks)
- Call appropriate service methods
- Catch exceptions and display error messages
- Format and display results

**Modules**:
- `interface.py`: CLI class with menu loop
- `display.py`: Helpers for formatting (tables, single todos)

**Constraints**:
- No business logic (no validation rules, no state management)
- All logic delegated to TodoService
- User-friendly error messages

**Phase II Evolution**: CLI becomes one interface option alongside API

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────┐
│            User (Terminal)                   │
└──────────────────┬──────────────────────────┘
                   │ Input (menu choice, text)
                   │ Output (tables, messages)
                   ▼
┌─────────────────────────────────────────────┐
│          CLI Layer (Interface)               │
│  ┌──────────────┐      ┌─────────────────┐  │
│  │ CLI Class    │      │ Display Helpers │  │
│  │ - show_menu()│      │ - format_table()│  │
│  │ - run_loop() │      │ - format_todo() │  │
│  └──────────────┘      └─────────────────┘  │
└──────────────────┬──────────────────────────┘
                   │ Method calls
                   │ (create_todo, get_all, etc.)
                   ▼
┌─────────────────────────────────────────────┐
│       Service Layer (Business Logic)         │
│  ┌──────────────────────────────────────┐   │
│  │ TodoService                          │   │
│  │ - _todos: dict[int, Todo]            │   │
│  │ - _next_id: int                      │   │
│  │ - create_todo(desc) → Todo           │   │
│  │ - get_all_todos() → list[Todo]       │   │
│  │ - update_todo(id, desc) → Todo       │   │
│  │ - complete_todo(id) → Todo           │   │
│  │ - delete_todo(id) → None             │   │
│  └──────────────────────────────────────┘   │
└──────────────────┬──────────────────────────┘
                   │ Create/mutate
                   │ objects
                   ▼
┌─────────────────────────────────────────────┐
│          Domain Layer (Models)               │
│  ┌──────────────────────────────────────┐   │
│  │ Todo                                 │   │
│  │ - id: int                            │   │
│  │ - description: str                   │   │
│  │ - status: "pending" | "complete"     │   │
│  │ - created_at: datetime               │   │
│  │ - updated_at: datetime               │   │
│  │ - completed_at: datetime | None      │   │
│  │ + create(id, desc) → Todo            │   │
│  │ + mark_complete() → None             │   │
│  │ + update_description(desc) → None    │   │
│  └──────────────────────────────────────┘   │
└─────────────────────────────────────────────┘
```

### Data Flow Examples

#### Example 1: Create Todo

```
User Input: "1" (menu choice) → "Buy groceries" (description)
    ↓
CLI Layer:
    - Read choice "1", route to add_todo_flow()
    - Prompt for description, read "Buy groceries"
    - Call service.create_todo("Buy groceries")
    ↓
Service Layer:
    - Validate: "Buy groceries".strip() is non-empty ✓
    - Get next_id: 1
    - Create: Todo.create(1, "Buy groceries")
    - Store: todos[1] = todo
    - Increment: next_id = 2
    - Return: todo
    ↓
CLI Layer:
    - Receive todo object
    - Display: "Todo #1 created: Buy groceries"
    ↓
User sees: Success message, returns to menu
```

#### Example 2: Mark Complete

```
User Input: "4" (menu choice) → "1" (todo ID)
    ↓
CLI Layer:
    - Read choice "4", route to complete_todo_flow()
    - Prompt for ID, read "1", convert to int
    - Call service.complete_todo(1)
    ↓
Service Layer:
    - Check: 1 in todos? Yes ✓
    - Get: todo = todos[1]
    - Call: todo.mark_complete()
    - Return: todo
    ↓
Domain Layer (Todo.mark_complete):
    - Check: status == "complete"? No
    - Set: status = "complete"
    - Set: completed_at = datetime.now(UTC)
    - Set: updated_at = datetime.now(UTC)
    ↓
CLI Layer:
    - Receive updated todo
    - Display: "Todo #1 marked as complete"
    ↓
User sees: Success message, returns to menu
```

#### Example 3: Error Handling

```
User Input: "5" (menu choice) → "99" (non-existent ID)
    ↓
CLI Layer:
    - Read choice "5", route to delete_todo_flow()
    - Prompt for ID, read "99", convert to int
    - Call service.delete_todo(99)
    ↓
Service Layer:
    - Check: 99 in todos? No ✗
    - Raise: TodoNotFoundError(99)
    ↓
CLI Layer (exception handler):
    - Catch: TodoNotFoundError
    - Extract: message = "Todo with ID 99 not found"
    - Display: error message in red/highlighted
    ↓
User sees: Error message, returns to menu (no crash)
```

## Error Handling Strategy

### Validation Layers

**Layer 1: CLI Input Parsing**
- Menu choice: Check 1-6 range
- Todo ID: Check if numeric, convert str→int
- Description: Check if provided (not None)

**Layer 2: Service Business Rules**
- Description: Validate non-empty after strip()
- Todo ID: Validate exists in storage
- No duplicate validation needed (IDs unique by design)

### Exception Hierarchy

```
Exception
  └── TodoNotFoundError(Exception)
        - Attributes: todo_id (int)
        - Message: "Todo with ID {todo_id} not found"
  └── ValidationError(Exception)
        - Attributes: field (str), message (str)
        - Message: {message}
```

### Error Handling Flow

```python
# CLI Layer Pattern
try:
    result = service.operation(...)
    display_success(result)
except TodoNotFoundError as e:
    display_error(f"Error: {e}")
except ValidationError as e:
    display_error(f"Validation Error: {e}")
except ValueError as e:
    display_error(f"Invalid input: {e}")
except Exception as e:
    display_error(f"Unexpected error: {e}")
# Always return to menu, never crash
```

### User Experience Goals

- **No Crashes**: All exceptions caught, friendly messages displayed
- **Retry Ability**: After error, user returns to menu (can retry)
- **Clear Messages**: Error text explains what went wrong and what's expected
- **Graceful Degradation**: Invalid input doesn't corrupt state or require restart

## Extensibility Considerations

### Phase II: Full-Stack Web Application

**Changes Required**:

1. **Data Model**: Add SQLModel inheritance
   ```python
   from sqlmodel import SQLModel, Field
   class Todo(SQLModel, table=True):  # Add this line only
       id: int = Field(primary_key=True)
       # Rest unchanged
   ```

2. **Service Layer**: Replace dict with database session
   ```python
   class TodoService:
       def __init__(self, session: Session):  # Inject session
           self.session = session

       def create_todo(self, description: str) -> Todo:
           todo = Todo.create(self._get_next_id(), description)
           self.session.add(todo)
           self.session.commit()
           return todo
   ```

3. **New API Layer**: Wrap service methods as FastAPI routes
   ```python
   @app.post("/todos", response_model=Todo, status_code=201)
   def create_todo_endpoint(description: str):
       return service.create_todo(description)
   ```

4. **CLI Unchanged**: Console interface continues to work alongside API

**Refactoring Required**: Minimal. Service method signatures identical.

### Phase III: AI-Powered Todo Chatbot

**Changes Required**:

1. **Tool Definitions**: Map service methods to AI tools
   ```python
   tools = [
       {
           "name": "create_todo",
           "description": "Create a new todo task",
           "input_schema": {"description": {"type": "string"}}
       },
       # ... other tools
   ]
   ```

2. **Tool Handlers**: Wrap service methods for AI responses
   ```python
   def handle_create_todo(description: str) -> dict:
       todo = service.create_todo(description)
       return todo.model_dump()  # Serialize for AI
   ```

3. **Conversational Layer**: Parse user natural language → tool calls

**Refactoring Required**: None to service layer. Add thin wrapper.

### Phase IV/V: Cloud Deployment

**Changes Required**:

1. **Stateless Services**: Replace in-memory dict with external DB
2. **Configuration**: Externalize settings (DB connection, timeouts)
3. **Observability**: Add logging, metrics, tracing
4. **Event Sourcing** (optional): Emit events on state changes

**Refactoring Required**: Infrastructure only. Business logic unchanged.

## Implementation Notes

### Entry Point Design

**File**: `src/main.py`

**Responsibilities**:
- Instantiate TodoService
- Instantiate CLI with service dependency
- Run CLI main loop
- Handle Ctrl+C gracefully (exit message)

**Example**:
```python
def main():
    service = TodoService()
    cli = CLI(service)
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")

if __name__ == "__main__":
    main()
```

### Menu Loop Design

**Flow**:
```
1. Display menu
2. Read choice (1-6)
3. Validate choice
4. Route to handler:
   - 1 → add_todo_flow()
   - 2 → list_todos_flow()
   - 3 → update_todo_flow()
   - 4 → complete_todo_flow()
   - 5 → delete_todo_flow()
   - 6 → break loop (exit)
5. Execute handler (with error handling)
6. Repeat (loop back to step 1)
```

**Exit Condition**: User selects option 6 or Ctrl+C

### Display Formatting

**Table Format** (for list_todos):
- Header row with column names
- Separator row with dashes
- Data rows aligned with header
- Timestamps in ISO 8601 format
- Descriptions truncated if >50 chars

**Single Todo Format** (for confirmations):
- Multi-line display
- Label: value pairs
- All fields shown

### Type Hints Strategy

**Usage**:
- All function parameters and return types annotated
- Complex types use typing module (Literal, Optional, etc.)
- Dataclass fields fully typed

**Benefits**:
- IDE autocomplete and error detection
- Self-documenting code
- Easier refactoring (type checker catches issues)

## Testing Strategy (Future)

**Note**: Tests are optional for Phase I but structured for future implementation.

### Unit Tests

**Coverage**:
- `test_todo_model.py`: Todo creation, state transitions, validation
- `test_todo_service.py`: Each CRUD operation, error cases
- `test_cli_display.py`: Formatting functions

**Approach**:
- Mock dependencies (inject empty dict into TodoService)
- Test one method at a time
- Verify state changes and return values

### Integration Tests

**Coverage**:
- `test_full_workflow.py`: End-to-end scenarios from spec
- User Story 1: Add + List
- User Story 2: Add + Complete + List
- User Story 3: Add + Update + List
- User Story 4: Add + Delete + List

**Approach**:
- Simulate user input sequences
- Capture output
- Verify expected results

## Risks and Mitigations

### Risk 1: ID Counter Overflow

**Likelihood**: Negligible (Python int unlimited)
**Impact**: None for Phase I
**Mitigation**: Not needed; document for Phase II (DB sequences handle this)

### Risk 2: Memory Exhaustion

**Likelihood**: Low (100-10,000 todos = ~1-100 KB)
**Impact**: Application crash if OOM
**Mitigation**: Success criteria bounds scope; Phase II adds persistence before this becomes an issue

### Risk 3: Unicode Handling

**Likelihood**: Medium (users may input emoji, foreign characters)
**Impact**: Low (Python 3 handles unicode natively)
**Mitigation**: Test with unicode; use UTF-8 encoding consistently

### Risk 4: Windows Path Issues

**Likelihood**: Low (no file I/O in Phase I)
**Impact**: None
**Mitigation**: N/A for Phase I; use pathlib in future phases

## Success Metrics

From specification success criteria:

- **SC-001**: Operations complete in <1 second ✓ (O(1) dict operations)
- **SC-002**: All 5 operations work in single session ✓ (menu loop design)
- **SC-003**: Handle 100+ todos without degradation ✓ (dict scales easily)
- **SC-004**: Clear error messages 100% of time ✓ (exception handling)
- **SC-005**: Data lost on restart ✓ (in-memory only)
- **SC-006**: Immediate consistency ✓ (single-threaded, no caching)
- **SC-007**: Code understandable in <10 min ✓ (three-layer architecture, docstrings)

## Dependencies

**Phase I Dependencies**: None (standard library only)

**Future Dependencies** (Phase II+):
- SQLModel: Data models with ORM
- FastAPI: Web API framework
- Pydantic: Data validation
- Alembic: Database migrations
- Pytest: Testing framework

## Deployment

**Phase I**: No deployment. Run locally with `uv run python src/main.py`

**Phase II+**: Docker, Kubernetes, cloud platforms (AWS, GCP, Azure)

## References

- Feature Specification: [spec.md](./spec.md)
- Constitution: `.specify/memory/constitution.md`
- Research: [research.md](./research.md)
- Data Model: [data-model.md](./data-model.md)
- Service Contracts: [contracts/service-operations.md](./contracts/service-operations.md)
- Quickstart: [quickstart.md](./quickstart.md)

---

**Plan Status**: ✅ Complete and ready for task generation (`/sp.tasks`)

**Next Steps**:
1. Run `/sp.tasks` to generate actionable task list from this plan
2. Tasks will be organized by user story priority (P1→P4)
3. Each task will reference specific files and acceptance criteria
4. Implementation can proceed via `/sp.implement` or manual coding

**Architectural Decision Records**: No significant decisions require ADR documentation at this stage. If refactoring decisions arise during implementation that impact future phases, document with `/sp.adr`.
