---

description: "Task list for In-Memory Console Todo Application (Phase I)"
---

# Tasks: In-Memory Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are OPTIONAL for Phase I. Test tasks are not included per specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Project uses src/ layout per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/, src/models/, src/services/, src/cli/)
- [X] T002 Initialize pyproject.toml with UV for Python 3.13+ project
- [X] T003 [P] Create README.md with basic project description and usage instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create TodoStatus type alias in src/models/todo.py (Literal["pending", "complete"])
- [X] T005 Create Todo dataclass in src/models/todo.py with all fields (id, description, status, created_at, updated_at, completed_at)
- [X] T006 Implement Todo.create() factory method in src/models/todo.py
- [X] T007 Implement Todo.mark_complete() method in src/models/todo.py
- [X] T008 Implement Todo.update_description() method in src/models/todo.py
- [X] T009 Create src/models/__init__.py to export Todo and TodoStatus
- [X] T010 [P] Create TodoNotFoundError exception class in src/services/exceptions.py
- [X] T011 [P] Create ValidationError exception class in src/services/exceptions.py
- [X] T012 [P] Create src/services/__init__.py to export TodoService and exceptions
- [X] T013 Create TodoService class skeleton in src/services/todo_service.py with __init__ method (initialize _todos dict and _next_id counter)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view all todos in a list

**Independent Test**: Run application, add multiple todos, list them to verify storage and display

### Implementation for User Story 1

- [X] T014 [US1] Implement TodoService.create_todo(description) method in src/services/todo_service.py
- [X] T015 [US1] Implement TodoService.get_all_todos() method in src/services/todo_service.py
- [X] T016 [P] [US1] Create display helper format_todo_table() in src/cli/display.py for listing todos
- [X] T017 [P] [US1] Create display helper format_single_todo() in src/cli/display.py for single todo display
- [X] T018 [P] [US1] Create src/cli/__init__.py to export CLI class
- [X] T019 [US1] Create CLI class skeleton in src/cli/interface.py with __init__ accepting TodoService
- [X] T020 [US1] Implement CLI.show_menu() method in src/cli/interface.py to display menu options
- [X] T021 [US1] Implement CLI._add_todo_flow() private method in src/cli/interface.py for adding todos
- [X] T022 [US1] Implement CLI._list_todos_flow() private method in src/cli/interface.py for listing todos
- [X] T023 [US1] Implement CLI.run() method skeleton in src/cli/interface.py with menu loop (handle options 1, 2, 6 only)
- [X] T024 [US1] Create src/main.py entry point: instantiate TodoService, instantiate CLI, call cli.run() with KeyboardInterrupt handling

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (add and list todos works)

---

## Phase 4: User Story 2 - Mark Todo Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete with timestamp tracking

**Independent Test**: Add a todo, mark it complete, verify status change and completion timestamp

### Implementation for User Story 2

- [ ] T025 [US2] Implement TodoService.complete_todo(todo_id) method in src/services/todo_service.py with idempotency
- [ ] T026 [US2] Implement CLI._complete_todo_flow() private method in src/cli/interface.py for marking todos complete
- [ ] T027 [US2] Update CLI.run() method in src/cli/interface.py to handle option 4 (mark complete)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently (add, list, complete)

---

## Phase 5: User Story 3 - Update Todo Description (Priority: P3)

**Goal**: Enable users to edit todo descriptions with validation

**Independent Test**: Add a todo, update its description, verify new description is stored and updated timestamp is recorded

### Implementation for User Story 3

- [ ] T028 [US3] Implement TodoService.update_todo(todo_id, new_description) method in src/services/todo_service.py
- [ ] T029 [US3] Implement CLI._update_todo_flow() private method in src/cli/interface.py for updating todo descriptions
- [ ] T030 [US3] Update CLI.run() method in src/cli/interface.py to handle option 3 (update todo)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently (add, list, complete, update)

---

## Phase 6: User Story 4 - Delete Todo (Priority: P4)

**Goal**: Enable users to delete todos from storage

**Independent Test**: Add todos, delete one, verify it no longer appears in list and remaining todos are unchanged

### Implementation for User Story 4

- [ ] T031 [US4] Implement TodoService.delete_todo(todo_id) method in src/services/todo_service.py
- [ ] T032 [US4] Implement CLI._delete_todo_flow() private method in src/cli/interface.py for deleting todos
- [ ] T033 [US4] Update CLI.run() method in src/cli/interface.py to handle option 5 (delete todo)

**Checkpoint**: All user stories should now be independently functional (full CRUD + complete operations)

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T034 [P] Add docstrings to all public functions in src/models/todo.py with parameter and return type documentation
- [ ] T035 [P] Add docstrings to all public methods in src/services/todo_service.py with parameter, return, and exception documentation
- [ ] T036 [P] Add docstrings to all public methods in src/cli/interface.py with parameter documentation
- [ ] T037 [P] Add type hints to all function signatures in src/cli/display.py
- [ ] T038 Verify all exceptions are caught and handled in CLI._add_todo_flow(), _list_todos_flow(), _update_todo_flow(), _complete_todo_flow(), _delete_todo_flow()
- [ ] T039 Test edge cases: empty list display, long descriptions (>50 chars truncation), unicode characters (emoji), invalid menu choices
- [ ] T040 Validate application startup and exit behavior (data lost on restart per FR-013)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Uses Todo model and TodoService from US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses Todo model and TodoService from US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Uses Todo model and TodoService from US1 but independently testable

### Within Each User Story

- Foundation tasks (Todo model, exceptions) before service implementation
- Service methods before CLI flows
- CLI flows before entry point integration
- Core implementation before polish

### Parallel Opportunities

**Setup Phase**:
- T002 (pyproject.toml) and T003 (README) can run in parallel after T001

**Foundational Phase**:
- T010 (TodoNotFoundError), T011 (ValidationError), T012 (__init__) can run in parallel
- After T009 (models __init__), exceptions can be created in parallel

**User Story 1**:
- T016 (format_todo_table), T017 (format_single_todo), T018 (__init__) can run in parallel
- Display helpers and __init__ files are independent

**User Story 2, 3, 4**:
- Each user story is independently parallelizable (different service methods and CLI flows)
- If team has 3 developers, US2, US3, US4 can all proceed simultaneously after US1

**Polish Phase**:
- T034, T035, T036, T037 (docstrings and type hints) can all run in parallel

---

## Parallel Example: User Story 1

```bash
# After Foundation complete, launch these in parallel:
Task T016: "Create display helper format_todo_table() in src/cli/display.py"
Task T017: "Create display helper format_single_todo() in src/cli/display.py"
Task T018: "Create src/cli/__init__.py to export CLI class"

# Then sequentially:
Task T014: "Implement TodoService.create_todo()"
Task T015: "Implement TodoService.get_all_todos()"
Task T019-T024: CLI integration (sequential due to dependencies)
```

---

## Parallel Example: Multiple User Stories

```bash
# After User Story 1 complete, launch all three in parallel:
Developer A: Phase 4 (User Story 2) - Tasks T025-T027
Developer B: Phase 5 (User Story 3) - Tasks T028-T030
Developer C: Phase 6 (User Story 4) - Tasks T031-T033

# Each completes independently and integrates into existing CLI.run() method
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T013) - CRITICAL blocking phase
3. Complete Phase 3: User Story 1 (T014-T024)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Run application
   - Add several todos
   - List todos and verify display
   - Exit and restart to confirm data loss (in-memory requirement)
5. Deploy/demo if ready (MVP complete!)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T013)
2. Add User Story 1 → Test independently → Deploy/Demo (MVP! - T014-T024)
3. Add User Story 2 → Test independently → Deploy/Demo (T025-T027)
4. Add User Story 3 → Test independently → Deploy/Demo (T028-T030)
5. Add User Story 4 → Test independently → Deploy/Demo (T031-T033)
6. Polish and finalize → Production ready (T034-T040)
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T013)
2. Team completes User Story 1 together (T014-T024) - **MVP CHECKPOINT**
3. Once US1 is done, split team:
   - Developer A: User Story 2 (T025-T027)
   - Developer B: User Story 3 (T028-T030)
   - Developer C: User Story 4 (T031-T033)
4. Stories complete and integrate independently
5. Team reconvenes for Polish phase (T034-T040)

---

## Task Details and Acceptance Criteria

### Phase 1: Setup

**T001**: Create project directory structure
- Acceptance: Directories exist: src/, src/models/, src/services/, src/cli/
- Files: None yet, just directories

**T002**: Initialize pyproject.toml
- Acceptance: Valid pyproject.toml with project name, Python 3.13+ requirement, UV configuration
- Dependencies: Standard library only (no external packages)

**T003**: Create README.md
- Acceptance: README explains project purpose, how to run (`uv run python src/main.py`), and Phase I scope
- Content: Project description from plan.md summary

### Phase 2: Foundational

**T004**: Create TodoStatus type
- Acceptance: Type alias defined as Literal["pending", "complete"]
- File: src/models/todo.py (create new file)

**T005**: Create Todo dataclass
- Acceptance: Dataclass with 6 fields: id (int), description (str), status (TodoStatus), created_at (datetime), updated_at (datetime), completed_at (datetime | None)
- Imports: from dataclasses import dataclass; from datetime import datetime, timezone; from typing import Literal

**T006**: Implement Todo.create()
- Acceptance: Static method that takes id and description, returns Todo with status="pending", timestamps set to now(UTC), completed_at=None
- Signature: `@staticmethod def create(id: int, description: str) -> "Todo"`

**T007**: Implement Todo.mark_complete()
- Acceptance: Method sets status="complete", completed_at=now(UTC), updated_at=now(UTC). Idempotent (no-op if already complete).
- Signature: `def mark_complete(self) -> None`

**T008**: Implement Todo.update_description()
- Acceptance: Method updates description (stripped), refreshes updated_at to now(UTC)
- Signature: `def update_description(self, new_description: str) -> None`

**T009**: Create src/models/__init__.py
- Acceptance: Exports Todo and TodoStatus: `from .todo import Todo, TodoStatus; __all__ = ["Todo", "TodoStatus"]`

**T010**: Create TodoNotFoundError
- Acceptance: Exception class with todo_id attribute, message format "Todo with ID {todo_id} not found"
- File: src/services/exceptions.py (create new file)
- Signature: `class TodoNotFoundError(Exception): def __init__(self, todo_id: int)`

**T011**: Create ValidationError
- Acceptance: Exception class with field and message attributes
- File: src/services/exceptions.py
- Signature: `class ValidationError(Exception): def __init__(self, field: str, message: str)`

**T012**: Create src/services/__init__.py
- Acceptance: Exports TodoService, TodoNotFoundError, ValidationError
- Content: `from .todo_service import TodoService; from .exceptions import TodoNotFoundError, ValidationError; __all__ = ["TodoService", "TodoNotFoundError", "ValidationError"]`

**T013**: Create TodoService skeleton
- Acceptance: Class with __init__ method initializing self._todos = {} and self._next_id = 1
- File: src/services/todo_service.py (create new file)
- Imports: from models import Todo; from .exceptions import TodoNotFoundError, ValidationError

### Phase 3: User Story 1

**T014**: Implement create_todo()
- Acceptance: Method validates description non-empty (raise ValidationError if empty), creates Todo via Todo.create(), stores in _todos dict, increments _next_id, returns Todo
- Signature: `def create_todo(self, description: str) -> Todo`
- Validation: `if not description.strip(): raise ValidationError("description", "Description cannot be empty")`

**T015**: Implement get_all_todos()
- Acceptance: Method returns list(self._todos.values()) sorted by id
- Signature: `def get_all_todos(self) -> list[Todo]`

**T016**: Create format_todo_table()
- Acceptance: Function takes list[Todo], returns formatted table string with headers (ID, Description, Status, Created, Updated, Completed), data rows, descriptions truncated at 50 chars
- File: src/cli/display.py (create new file)
- Signature: `def format_todo_table(todos: list[Todo]) -> str`

**T017**: Create format_single_todo()
- Acceptance: Function takes Todo, returns multi-line formatted string with all fields labeled
- File: src/cli/display.py
- Signature: `def format_single_todo(todo: Todo) -> str`

**T018**: Create src/cli/__init__.py
- Acceptance: Exports CLI class: `from .interface import CLI; __all__ = ["CLI"]`

**T019**: Create CLI class skeleton
- Acceptance: Class with __init__ accepting TodoService, stores as self.service
- File: src/cli/interface.py (create new file)
- Signature: `class CLI: def __init__(self, service: TodoService)`

**T020**: Implement show_menu()
- Acceptance: Method prints menu with 6 options (1. Add Todo, 2. List Todos, 3. Update Todo, 4. Mark Complete, 5. Delete Todo, 6. Exit)
- Signature: `def show_menu(self) -> None`

**T021**: Implement _add_todo_flow()
- Acceptance: Private method prompts for description, calls service.create_todo(), displays success message or error. Catches ValidationError.
- Signature: `def _add_todo_flow(self) -> None`

**T022**: Implement _list_todos_flow()
- Acceptance: Private method calls service.get_all_todos(), formats with format_todo_table(), prints result. Shows "No todos found" if empty.
- Signature: `def _list_todos_flow(self) -> None`

**T023**: Implement run() skeleton
- Acceptance: Method runs infinite loop: show_menu(), read choice, route to handler for options 1 (add), 2 (list), 6 (break). Options 3-5 print "Not implemented yet".
- Signature: `def run(self) -> None`

**T024**: Create src/main.py
- Acceptance: Entry point with main() function that instantiates TodoService, CLI(service), calls cli.run() wrapped in try/except KeyboardInterrupt (print "Goodbye!")
- Includes: `if __name__ == "__main__": main()`

### Phase 4: User Story 2

**T025**: Implement complete_todo()
- Acceptance: Method checks todo_id exists (raise TodoNotFoundError if not), gets todo, calls todo.mark_complete(), returns todo
- Signature: `def complete_todo(self, todo_id: int) -> Todo`

**T026**: Implement _complete_todo_flow()
- Acceptance: Private method prompts for ID (validate int), calls service.complete_todo(), displays success or error. Catches TodoNotFoundError, ValueError.
- Signature: `def _complete_todo_flow(self) -> None`

**T027**: Update run() for option 4
- Acceptance: CLI.run() routes option 4 to self._complete_todo_flow()

### Phase 5: User Story 3

**T028**: Implement update_todo()
- Acceptance: Method validates description non-empty (raise ValidationError), checks todo_id exists (raise TodoNotFoundError), gets todo, calls todo.update_description(), returns todo
- Signature: `def update_todo(self, todo_id: int, new_description: str) -> Todo`

**T029**: Implement _update_todo_flow()
- Acceptance: Private method prompts for ID and new description, calls service.update_todo(), displays success or error. Catches TodoNotFoundError, ValidationError, ValueError.
- Signature: `def _update_todo_flow(self) -> None`

**T030**: Update run() for option 3
- Acceptance: CLI.run() routes option 3 to self._update_todo_flow()

### Phase 6: User Story 4

**T031**: Implement delete_todo()
- Acceptance: Method checks todo_id exists (raise TodoNotFoundError), deletes from _todos dict (del self._todos[todo_id])
- Signature: `def delete_todo(self, todo_id: int) -> None`

**T032**: Implement _delete_todo_flow()
- Acceptance: Private method prompts for ID, calls service.delete_todo(), displays success or error. Catches TodoNotFoundError, ValueError.
- Signature: `def _delete_todo_flow(self) -> None`

**T033**: Update run() for option 5
- Acceptance: CLI.run() routes option 5 to self._delete_todo_flow()

### Phase 7: Polish

**T034-T037**: Add documentation
- Acceptance: All public functions/methods have docstrings explaining purpose, parameters, return values, raised exceptions
- Format: Google-style docstrings

**T038**: Verify exception handling
- Acceptance: All CLI flow methods have try/except blocks catching relevant exceptions (TodoNotFoundError, ValidationError, ValueError)

**T039**: Test edge cases
- Acceptance: Manual testing confirms: empty list shows message, long descriptions truncate, unicode works, invalid choices handled

**T040**: Validate behavior
- Acceptance: Application starts cleanly, exits gracefully, data lost on restart

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Total Task Summary

- **Total Tasks**: 40
- **Setup**: 3 tasks (T001-T003)
- **Foundational**: 10 tasks (T004-T013)
- **User Story 1 (P1 - MVP)**: 11 tasks (T014-T024)
- **User Story 2 (P2)**: 3 tasks (T025-T027)
- **User Story 3 (P3)**: 3 tasks (T028-T030)
- **User Story 4 (P4)**: 3 tasks (T031-T033)
- **Polish**: 7 tasks (T034-T040)

**Parallel Opportunities**: 11 tasks marked [P] can run in parallel within their phases

**MVP Scope**: Tasks T001-T024 (27 tasks) deliver minimum viable product (add and list todos)

**Incremental Value**: Each user story phase (3 tasks average) adds independent, testable value
