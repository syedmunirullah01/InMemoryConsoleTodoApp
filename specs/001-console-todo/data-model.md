# Data Model: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo
**Date**: 2026-02-05
**Phase**: 1 (Design)

## Overview

This document defines the core data structures for the todo application. The design prioritizes simplicity for Phase I while ensuring seamless evolution to database-backed storage (Phase II), AI tool integration (Phase III), and cloud deployment (Phase IV-V).

## Core Entities

### Todo

**Purpose**: Represents a single todo item with full lifecycle tracking.

**Attributes**:

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-increment | Unique identifier, starts at 1 |
| `description` | str | Yes | - | Task description, non-empty |
| `status` | str | Yes | "pending" | Current state: "pending" or "complete" |
| `created_at` | datetime | Yes | now() | When todo was created (UTC) |
| `updated_at` | datetime | Yes | now() | Last modification time (UTC) |
| `completed_at` | datetime \| None | No | None | When marked complete (UTC, None if pending) |

**Validation Rules**:

- `id`: Positive integer, unique across all todos
- `description`: Non-empty string (after stripping whitespace), max length unrestricted
- `status`: Literal["pending", "complete"] only
- `created_at`: Immutable after creation
- `updated_at`: Updated on any modification (description change, status change)
- `completed_at`: Set only when status becomes "complete", immutable thereafter

**State Transitions**:

```
[New Todo]
    ↓ (create)
[Pending: status="pending", completed_at=None]
    ↓ (update description)
[Pending: updated_at refreshed]
    ↓ (mark complete)
[Complete: status="complete", completed_at=now(), updated_at=now()]
    ↓ (mark complete again)
[Complete: no change, idempotent]
    ↓ (delete)
[Removed from storage]
```

**Business Rules**:

1. **Creation**: New todos start with status="pending", completed_at=None
2. **ID Assignment**: IDs auto-increment from 1, never reused after deletion
3. **Timestamp Precision**: All timestamps are timezone-aware UTC
4. **Immutability**: created_at never changes; completed_at only set once
5. **Completion Idempotency**: Marking a completed todo complete again is allowed (no-op)
6. **Update Restrictions**: Cannot update description after completion (design choice for Phase I simplicity)

**Phase II Migration Notes**:

- Maps directly to SQLModel with table=True
- `id` becomes primary key with auto-increment
- Timestamps become TIMESTAMP columns
- `status` becomes ENUM('pending', 'complete')
- Add indexes on `status` and `created_at` for queries

**Phase III AI Tool Notes**:

- Each field becomes tool parameter (description) or return value (id, timestamps)
- Status enum enables AI to understand todo lifecycle
- Timestamps allow temporal queries ("todos created today")

## Storage Model (Phase I)

### In-Memory Store

**Structure**: Dictionary with integer keys

```python
todos: dict[int, Todo] = {}
```

**Operations**:

- **Create**: `todos[next_id] = Todo(...)`; O(1)
- **Read by ID**: `todos.get(id)`; O(1)
- **Read all**: `list(todos.values())`; O(n)
- **Update**: `todos[id].field = value`; O(1)
- **Delete**: `del todos[id]`; O(1)

**ID Generation**:

- Counter variable: `next_id: int = 1`
- Incremented after each creation
- Never decremented (deleted IDs not reused)

**Concurrency**: None (single-threaded CLI, no concurrent access)

**Persistence**: None (data lost on exit, per requirement FR-013)

## Data Validation

### Input Validation (CLI Layer)

- **Todo ID**: Check if string is numeric, convert to int
- **Description**: Check if non-empty after strip()
- **Menu Choice**: Check if 1-6 range

### Business Validation (Service Layer)

- **Todo Exists**: Check `id in todos` before operations
- **Description Non-Empty**: Validate `len(description.strip()) > 0`
- **Status Enum**: Ensure status is "pending" or "complete"

### Error Responses

| Validation Failure | Exception Type | User Message |
|-------------------|----------------|--------------|
| Todo not found | TodoNotFoundError | "Todo with ID {id} not found" |
| Empty description | ValidationError | "Description cannot be empty" |
| Invalid ID format | ValueError | "Invalid ID: must be a number" |
| Invalid menu choice | ValueError | "Invalid choice: enter 1-6" |

## Display Format

### List View (All Todos)

```
ID | Description          | Status   | Created             | Updated             | Completed
---+----------------------+----------+---------------------+---------------------+---------------------
1  | Buy groceries        | pending  | 2026-02-05 10:30:00 | 2026-02-05 10:30:00 | -
2  | Write documentation  | complete | 2026-02-05 09:15:00 | 2026-02-05 11:45:00 | 2026-02-05 11:45:00
```

**Formatting Rules**:

- Timestamps: ISO 8601 format (YYYY-MM-DD HH:MM:SS), UTC timezone
- Description: Truncate to 50 chars if longer, append "..."
- Completed: Show "-" if None
- Sort order: By ID ascending (creation order)

### Single Todo View

```
Todo #1
Description: Buy groceries
Status: pending
Created: 2026-02-05 10:30:00
Updated: 2026-02-05 10:30:00
Completed: -
```

## Data Model Evolution Path

### Phase I → Phase II (Database Storage)

**Changes Required**:

1. Add SQLModel import and inheritance: `class Todo(SQLModel, table=True)`
2. Add Field annotations: `id: int = Field(primary_key=True)`
3. Replace dict with database session: `session.add(todo)`, `session.query(Todo)`
4. Add alembic migrations for schema changes
5. **No changes to field names, types, or validation logic**

**Backward Compatibility**: Phase I code becomes Phase II domain models without refactoring.

### Phase II → Phase III (AI Tool Integration)

**Changes Required**:

1. Wrap service methods as AI tools: `@tool` decorator
2. Add tool schemas from Todo fields: `input_schema = {"description": "string"}`
3. Return Todo objects serialized to JSON: `todo.model_dump()`
4. **No changes to business logic or data model**

**Backward Compatibility**: Phase II service layer becomes Phase III tool implementations directly.

### Phase III → Phase IV/V (Cloud Deployment)

**Changes Required**:

1. Add database connection pooling for multi-instance deployment
2. Add event sourcing (optional): Emit TodoCreated, TodoCompleted events
3. Add caching layer (Redis): Cache frequently accessed todos
4. **No changes to data model fields or validation rules**

**Backward Compatibility**: Todo entity remains unchanged, infrastructure adapts around it.

## Data Model Compliance

### Constitution Principle Alignment

- **Principle I (Simplicity)**: Minimal fields, standard Python types, no premature optimization
- **Principle II (Separation)**: Todo is pure data model, no business logic embedded
- **Principle III (Deterministic)**: Immutable fields (id, created_at), explicit state transitions
- **Principle V (Forward Compatible)**: Field names/types map directly to SQLModel/FastAPI
- **Principle VI (Clean Code)**: Clear field names, documented validation rules

### Success Criteria Alignment

- **SC-003**: Dictionary storage handles 100+ todos efficiently
- **SC-006**: Mutable fields (status, description, updated_at) enable immediate consistency
- **SC-007**: Simple structure (6 fields, 2 state values) understandable in <10 minutes

## Appendix: Python Implementation Sketch

**Note**: This is NOT implementation code, but illustrates the data model design.

```python
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Literal

TodoStatus = Literal["pending", "complete"]

@dataclass
class Todo:
    """Represents a single todo item."""
    id: int
    description: str
    status: TodoStatus
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None = None

    @staticmethod
    def create(id: int, description: str) -> "Todo":
        """Factory method for new todos."""
        now = datetime.now(timezone.utc)
        return Todo(
            id=id,
            description=description.strip(),
            status="pending",
            created_at=now,
            updated_at=now,
            completed_at=None
        )

    def mark_complete(self) -> None:
        """Transition todo to completed state."""
        if self.status == "complete":
            return  # Idempotent
        now = datetime.now(timezone.utc)
        self.status = "complete"
        self.updated_at = now
        self.completed_at = now

    def update_description(self, new_description: str) -> None:
        """Update todo description and refresh timestamp."""
        self.description = new_description.strip()
        self.updated_at = datetime.now(timezone.utc)
```

## References

- Feature Specification: `specs/001-console-todo/spec.md` (Key Entities section)
- Research Document: `specs/001-console-todo/research.md` (Data Storage Pattern)
- SQLModel Documentation: https://sqlmodel.tiangolo.com/ (Phase II preparation)
- Python dataclasses: https://docs.python.org/3/library/dataclasses.html
