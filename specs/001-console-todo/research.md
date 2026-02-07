# Research: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo
**Date**: 2026-02-05
**Phase**: 0 (Research & Technology Selection)

## Overview

This document captures research findings and technology decisions for implementing a clean, extensible Python console todo application that serves as Phase I of a five-phase evolution toward a cloud-native system.

## Technology Stack Decisions

### Language & Version

**Decision**: Python 3.13+

**Rationale**:
- Constitution mandates Python for Phase I
- Python 3.13 includes latest type hinting improvements (PEP 698, 692)
- Built-in dataclasses with slots for efficient in-memory storage
- Mature datetime handling in standard library
- Strong support for future SQLModel migration (Phase II)

**Alternatives Considered**:
- Python 3.11/3.12: Missing latest type system improvements
- Python 3.10: Lacks match/case statements useful for CLI command routing

### Dependency Management

**Decision**: UV package manager

**Rationale**:
- Specification explicitly requires UV
- Fast, modern Python package manager
- Compatible with standard pyproject.toml
- Handles virtual environments automatically
- Future-proof for Phase II dependencies (FastAPI, SQLModel)

**Alternatives Considered**:
- pip + venv: Manual virtual environment management
- poetry: More complex than needed for Phase I

### Data Storage Pattern

**Decision**: In-memory dictionary with integer keys

**Rationale**:
- O(1) lookup by todo ID
- Maintains insertion order (Python 3.7+)
- Easy to iterate for listing operations
- No persistence overhead
- Directly maps to future database primary keys

**Alternatives Considered**:
- List storage: O(n) lookup by ID, requires linear search
- In-memory SQLite: Violates "no databases" constraint
- Custom linked list: Unnecessary complexity for Phase I

### Timestamp Handling

**Decision**: Python datetime.datetime from standard library

**Rationale**:
- Timezone-aware support (datetime.now(timezone.utc))
- ISO 8601 formatting via .isoformat()
- Direct SQLModel compatibility (Phase II)
- No external dependencies (no arrow, pendulum)

**Alternatives Considered**:
- Unix timestamps (int): Less readable, loses timezone info
- String timestamps: No datetime math, error-prone parsing
- Third-party libraries: Violates standard library constraint

## Architecture Patterns

### Layered Architecture

**Decision**: Three-layer clean architecture (Domain → Service → Interface)

**Rationale**:
- Domain Layer: Pure data models (Todo entity)
- Service Layer: Business logic (CRUD operations)
- Interface Layer: CLI presentation and input handling
- Constitution Principle II: Clear Separation of Concerns
- Each layer testable in isolation
- Direct mapping to FastAPI structure (Phase II)

**Alternatives Considered**:
- Single-file script: Violates separation of concerns
- Hexagonal architecture: Too complex for Phase I scope
- Repository pattern: Unnecessary abstraction for in-memory storage

### State Management

**Decision**: TodoService class with encapsulated state

**Rationale**:
- No global mutable variables (Constitution Principle III)
- State passed explicitly (todos dict, id_counter)
- Service instance created at application start
- Easy to inject mock storage for testing
- Supports future persistence layer swap (Phase II)

**Alternatives Considered**:
- Global dictionary: Violates deterministic behavior principle
- Singleton pattern: Harder to test, unnecessary for single-threaded CLI
- Module-level state: Hidden state, fails testability requirements

### Error Handling Strategy

**Decision**: Result-based error handling with typed exceptions

**Rationale**:
- Custom exception types (TodoNotFoundError, ValidationError)
- Exceptions caught at CLI boundary, never propagate to user
- Error messages formatted for console display
- Validates early (at service layer before state mutation)
- Future API error responses map directly (Phase II)

**Alternatives Considered**:
- Return codes (None = error): Ambiguous, Pythonic to use exceptions
- Result monad pattern: Over-engineered for Python, standard library lacks
- Bare exceptions: Harder to catch specific errors at CLI boundary

## CLI Design Patterns

### Menu-Based Interaction

**Decision**: Numbered menu with command loop

**Rationale**:
- User-friendly for non-technical users
- Clear command mapping (1=Add, 2=List, etc.)
- Easy input validation (check 1-6 range)
- Aligns with spec assumption: "numbered menu system"

**Alternatives Considered**:
- Command-line arguments (e.g., `todo add "task"`): Requires shell knowledge
- REPL-style commands: More typing, less discoverable
- Curses/TUI framework: Violates "no frameworks" constraint

### Input Validation Flow

**Decision**: Validate at CLI layer, enforce at service layer

**Rationale**:
- CLI: Parse and convert inputs (str→int for IDs)
- Service: Enforce business rules (non-empty description, ID exists)
- Double validation prevents logic errors
- Service layer validation ensures API reuse (Phase II)

**Alternatives Considered**:
- Validation only at CLI: Business logic leaks into presentation
- Validation only at service: Poor UX, unclear error messages

## Forward Compatibility Design

### SQLModel Preparation

**Decision**: Use dataclass fields matching SQLModel patterns

**Rationale**:
- Field names match database conventions (id, created_at, updated_at)
- Optional fields typed correctly (completed_at: datetime | None)
- Enum for status (pending/complete) becomes DB enum in Phase II
- No refactoring needed, just add SQLModel decorators

**Example Migration Path**:
```python
# Phase I (dataclass)
@dataclass
class Todo:
    id: int
    description: str
    status: str
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None = None

# Phase II (SQLModel) - add one line
from sqlmodel import SQLModel, Field
@dataclass
class Todo(SQLModel, table=True):  # Only change
    id: int = Field(primary_key=True)
    # ... rest unchanged
```

### FastAPI Endpoint Mapping

**Decision**: Service methods structured as future API operations

**Rationale**:
- `create_todo(description)` → `POST /todos`
- `get_all_todos()` → `GET /todos`
- `get_todo_by_id(id)` → `GET /todos/{id}`
- `update_todo(id, description)` → `PUT /todos/{id}`
- `complete_todo(id)` → `PATCH /todos/{id}/complete`
- `delete_todo(id)` → `DELETE /todos/{id}`

Service layer becomes FastAPI route handlers with minimal adaptation.

### AI Agent Tool Design

**Decision**: Pure functions with clear input/output contracts

**Rationale**:
- Each service method: deterministic, no side effects (except state)
- Clear docstrings describe parameters and return values
- Exceptions define failure modes
- Functions become AI tools in Phase III with minimal wrapping

**Example Tool Mapping**:
```python
# Phase I service method
def create_todo(description: str) -> Todo:
    """Create a new todo with the given description."""
    # Implementation

# Phase III AI tool definition
{
    "name": "create_todo",
    "description": "Create a new todo with the given description",
    "input_schema": {"description": {"type": "string"}}
}
```

## Project Structure Decisions

**Decision**: Single-project structure with src/ layout

**Rationale**:
- Phase I is console-only (no frontend/backend split)
- src/ layout is Python best practice
- Clear module separation: models, services, cli, main
- Future Phase II adds backend/ and frontend/ as peers

**Structure**:
```
project_root/
├── src/
│   ├── models/          # Domain entities (Todo)
│   ├── services/        # Business logic (TodoService)
│   ├── cli/             # Console interface (CLI, display)
│   └── main.py          # Entry point
├── tests/               # Future unit/integration tests
├── pyproject.toml       # UV project config
└── README.md            # Usage instructions
```

## Performance Considerations

**Decision**: No optimization for Phase I

**Rationale**:
- Constitution Principle VII: No premature optimization
- In-memory dictionary operations are O(1) for get/set/delete
- List iteration (display all todos) is O(n), acceptable for 100-10,000 items
- Success criteria: "100 todos without degradation" easily met
- Phase IV/V will address scale with databases and caching

**Benchmarks** (standard Python dict):
- Insert: O(1), ~0.000001 seconds
- Lookup: O(1), ~0.000001 seconds
- Iterate 10,000 items: O(n), ~0.001 seconds

## Testing Strategy (Future)

**Decision**: Unit tests for services, integration tests for full flow

**Note**: Tests are optional for Phase I per specification, documented for future phases.

**Unit Tests** (when implemented):
- Test TodoService methods in isolation
- Mock storage (inject empty dict)
- Verify business logic (validation, state transitions)

**Integration Tests** (when implemented):
- Test CLI + Service + Models together
- Simulate user input sequences
- Verify end-to-end scenarios from spec

## Risk Analysis

### Risk 1: ID Counter Overflow

**Likelihood**: Low (Python int has no practical max)
**Impact**: None for Phase I (10,000 todos target)
**Mitigation**: None needed; document for Phase II (database sequence)

### Risk 2: Memory Exhaustion

**Likelihood**: Low (100-10,000 todos ~1-100 KB)
**Impact**: Medium (app crash if OOM)
**Mitigation**: Success criteria bounds scope; Phase II adds persistence

### Risk 3: Unicode Handling

**Likelihood**: Medium (users may input emojis, foreign characters)
**Impact**: Low (Python 3 handles unicode natively)
**Mitigation**: Test with unicode in descriptions; use UTF-8 encoding

## Open Questions

None. All specification requirements are clear and implementable with standard library Python 3.13.

## References

- Python 3.13 Documentation: https://docs.python.org/3.13/
- PEP 698 (Type Hints): https://peps.python.org/pep-0698/
- Clean Architecture (Martin): Layered separation pattern
- Constitution v1.0.0: `.specify/memory/constitution.md`
- Feature Specification: `specs/001-console-todo/spec.md`
