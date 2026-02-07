# Quickstart Guide: In-Memory Console Todo Application (Phase I)

**Feature**: 001-console-todo
**Date**: 2026-02-05
**Audience**: Developers, AI agents, evaluators

## Overview

This quickstart guide provides step-by-step instructions for setting up, running, and using the In-Memory Python Console Todo Application. It covers installation, basic usage, and common workflows.

## Prerequisites

- **Python**: Version 3.13 or higher
- **UV**: Package manager (install: `pip install uv`)
- **Operating System**: Windows, macOS, or Linux
- **Terminal**: Command-line access

## Installation

### 1. Clone Repository (If Applicable)

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Setup Python Environment

```bash
# Initialize UV project (if not already done)
uv init

# Install dependencies (none for Phase I, but sets up environment)
uv sync
```

### 3. Verify Installation

```bash
# Check Python version
uv run python --version
# Expected: Python 3.13.x or higher
```

## Running the Application

### Start the Todo App

```bash
uv run python src/main.py
```

**Expected Output**:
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

## Basic Usage

### 1. Add Your First Todo

**Steps**:
1. Select option `1` (Add Todo)
2. Enter description when prompted: `Buy groceries`
3. Press Enter

**Example**:
```
Enter your choice (1-6): 1
Enter todo description: Buy groceries
Todo #1 created: Buy groceries
```

### 2. View All Todos

**Steps**:
1. Select option `2` (List Todos)
2. View todos in table format

**Example**:
```
Enter your choice (1-6): 2

ID | Description          | Status   | Created             | Updated             | Completed
---+----------------------+----------+---------------------+---------------------+---------------------
1  | Buy groceries        | pending  | 2026-02-05 10:30:00 | 2026-02-05 10:30:00 | -
```

### 3. Mark Todo Complete

**Steps**:
1. Select option `4` (Mark Todo Complete)
2. Enter todo ID when prompted: `1`
3. Press Enter

**Example**:
```
Enter your choice (1-6): 4
Enter todo ID to mark complete: 1
Todo #1 marked as complete
```

### 4. Update Todo Description

**Steps**:
1. Select option `3` (Update Todo)
2. Enter todo ID when prompted: `1`
3. Enter new description: `Buy groceries and milk`
4. Press Enter

**Example**:
```
Enter your choice (1-6): 3
Enter todo ID: 1
Enter new description: Buy groceries and milk
Todo #1 updated
```

### 5. Delete Todo

**Steps**:
1. Select option `5` (Delete Todo)
2. Enter todo ID when prompted: `1`
3. Press Enter

**Example**:
```
Enter your choice (1-6): 5
Enter todo ID to delete: 1
Todo #1 deleted
```

### 6. Exit Application

**Steps**:
1. Select option `6` (Exit)
2. Application closes, all data is lost

**Example**:
```
Enter your choice (1-6): 6
Goodbye!
```

## Common Workflows

### Workflow 1: Daily Task Management

**Scenario**: Track daily tasks from start to finish

```
1. Start application
2. Add task: "Review pull requests" (ID 1)
3. Add task: "Update documentation" (ID 2)
4. Add task: "Team meeting at 2pm" (ID 3)
5. List todos (see all 3 tasks)
6. Complete task 1 (mark "Review pull requests" done)
7. Complete task 3 (mark "Team meeting" done)
8. List todos (see task 2 still pending, 1 and 3 complete)
9. Exit (data lost for fresh start tomorrow)
```

### Workflow 2: Quick Note Taking

**Scenario**: Capture ideas quickly without persistence

```
1. Start application
2. Add: "Research Python dataclasses"
3. Add: "Check SQLModel documentation"
4. Add: "Review FastAPI tutorial"
5. List todos (review captured ideas)
6. Delete idea 2 (no longer needed)
7. Update idea 3: "Review FastAPI and Pydantic tutorial"
8. Exit (ideas discarded after review)
```

### Workflow 3: Error Recovery

**Scenario**: Handle invalid inputs gracefully

```
1. Start application
2. Try to mark todo 99 complete (error: "Todo with ID 99 not found")
3. Add todo with empty description (error: "Description cannot be empty")
4. Enter invalid menu choice 7 (error: "Invalid choice: enter 1-6")
5. Enter valid inputs and retry
6. Application continues without crashing
```

## Validation Examples

### Valid Inputs

| Operation | Input | Result |
|-----------|-------|--------|
| Add Todo | "Buy groceries" | Todo #1 created |
| Add Todo | "Task with emoji 🎯" | Todo #2 created (unicode supported) |
| Update Todo | ID=1, "New description" | Todo #1 updated |
| Complete Todo | ID=1 | Todo #1 marked complete |
| Complete Todo | ID=1 (again) | No change (idempotent) |

### Invalid Inputs (Error Handling)

| Operation | Input | Error Message |
|-----------|-------|---------------|
| Add Todo | "" (empty) | "Description cannot be empty" |
| Add Todo | "   " (whitespace) | "Description cannot be empty" |
| Update Todo | ID=99 | "Todo with ID 99 not found" |
| Complete Todo | ID=abc | "Invalid ID: must be a number" |
| Menu Choice | 7 | "Invalid choice: enter 1-6" |

## Expected Behavior

### Data Persistence

**Important**: This is an in-memory application. All data is lost when you exit.

**Test**:
```bash
# Session 1
$ uv run python src/main.py
> Add todo "Task 1"
> Exit

# Session 2
$ uv run python src/main.py
> List todos
> Expected: "No todos found" (data from Session 1 is gone)
```

### ID Assignment

**Behavior**: IDs auto-increment and are never reused.

**Test**:
```
1. Add todo (gets ID 1)
2. Add todo (gets ID 2)
3. Delete todo 1
4. Add todo (gets ID 3, NOT 1)
```

### Timestamp Format

**Behavior**: All timestamps are UTC in ISO 8601 format.

**Example**: `2026-02-05 10:30:00`

### Unicode Support

**Behavior**: Descriptions support emoji and international characters.

**Test**:
```
Add todo: "学习 Python 🐍"
Expected: Todo created successfully with emoji and Chinese characters
```

## Troubleshooting

### Issue: "Python 3.13 not found"

**Solution**:
```bash
# Install Python 3.13
# macOS: brew install python@3.13
# Linux: apt install python3.13
# Windows: Download from python.org

# Verify version
python3.13 --version
```

### Issue: "uv command not found"

**Solution**:
```bash
# Install UV package manager
pip install uv

# Verify installation
uv --version
```

### Issue: "Module not found" errors

**Solution**:
```bash
# Ensure you're running from project root
cd <project-directory>

# Run with uv (sets up environment automatically)
uv run python src/main.py
```

### Issue: Application crashes on invalid input

**Expected Behavior**: Application should NOT crash. All errors are caught and displayed as messages.

**If crashing**: This is a bug. Report with:
- Input that caused crash
- Full error stack trace
- Python version

### Issue: Todos persist between runs

**Expected Behavior**: Todos should NOT persist. Data is in-memory only.

**If persisting**: This is a bug violating FR-013 (in-memory constraint).

## Performance Expectations

### Success Criteria Validation

| Criteria | Test | Expected Result |
|----------|------|-----------------|
| SC-001: 1 second response | Add todo, time operation | Complete in <1 second |
| SC-002: All 5 operations work | Try add, list, update, complete, delete | All succeed |
| SC-003: Handle 100 todos | Add 100 todos, list them | No errors or slowdown |
| SC-004: Clear error messages | Try invalid ID, empty description | Friendly error displayed |
| SC-005: Data lost on restart | Add todos, exit, restart, list | No todos found |
| SC-006: Immediate consistency | Add todo, list immediately | New todo appears |

## Next Steps

### For Developers

1. **Review Code Structure**: See `src/` directory for layered architecture
   - `src/models/`: Data models (Todo entity)
   - `src/services/`: Business logic (TodoService)
   - `src/cli/`: Console interface
   - `src/main.py`: Application entry point

2. **Run Tests** (if implemented):
   ```bash
   uv run pytest tests/
   ```

3. **Extend Functionality**: Add features following Phase I patterns

### For Evaluators

1. **Verify Specification Compliance**: Test all acceptance scenarios from `specs/001-console-todo/spec.md`
2. **Check Constitution Compliance**: Review code against principles in `.specify/memory/constitution.md`
3. **Test Edge Cases**: Try long descriptions, unicode, invalid inputs
4. **Measure Success Criteria**: Time operations, test with 100+ todos

### For Phase II Preparation

1. **Database Integration**: Replace `TodoService` storage with SQLModel
2. **API Development**: Wrap service methods as FastAPI endpoints
3. **Frontend**: Build React/Vue app calling the API
4. **Migration**: Refer to `data-model.md` for SQLModel migration path

## FAQ

**Q: Why is data lost when I exit?**
A: Phase I is in-memory only by design (requirement FR-013). Phase II will add database persistence.

**Q: Can I save todos to a file?**
A: No, Phase I intentionally avoids file I/O. This will be added in Phase II.

**Q: What's the maximum number of todos?**
A: No hard limit. Success criteria requires handling 100 todos. Practical limit is system memory.

**Q: Can I undo marking a todo complete?**
A: No, Phase I doesn't include status reversal. Add this in future if needed.

**Q: How do I run automated tests?**
A: Tests are optional for Phase I. If implemented: `uv run pytest tests/`

**Q: Can multiple users use this simultaneously?**
A: No, Phase I is single-user, single-process. Phase IV adds multi-user support.

## Support

For issues, questions, or contributions:
- Review specification: `specs/001-console-todo/spec.md`
- Review architecture: `specs/001-console-todo/plan.md`
- Check constitution: `.specify/memory/constitution.md`
- Contact: [Your contact information]

## License

[Your license information]

---

**Last Updated**: 2026-02-05
**Version**: 1.0.0 (Phase I)
