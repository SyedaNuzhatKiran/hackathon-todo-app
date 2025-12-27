# CLI Interface Contract: Phase I Todo Console App

**Feature**: Phase I - Simple CRUD Todo Console App
**Date**: 2025-12-27
**Version**: 1.0.0
**Status**: Complete

## Overview

This document defines the complete command-line interface contract for Phase I. It specifies all user interactions, menu options, input/output formats, prompts, error messages, and display patterns.

## Application Lifecycle

### Startup Sequence

1. Application launches via `python src/main.py`
2. TodoManager instance initialized (empty task list)
3. Welcome message displayed
4. Main menu displayed
5. Await user input

**Welcome Message**:
```
========================================
    Todo List Manager - Phase I
========================================

Welcome! Manage your tasks with ease.

```

### Main Loop

Repeats until user selects Exit option:

1. Display main menu
2. Prompt for user choice
3. Validate input
4. Execute selected operation
5. Display result
6. Return to step 1

### Shutdown Sequence

1. User selects option 7 (Exit)
2. Goodbye message displayed
3. Application terminates
4. All data lost (in-memory only)

**Goodbye Message**:
```
========================================
Thank you for using Todo List Manager!
All tasks have been cleared from memory.
========================================
```

## Main Menu

### Menu Display Format

```
========================================
           MAIN MENU
========================================

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

========================================
Enter your choice (1-7):
```

### Menu Options

| Option | Label | Description | Input Required |
| ------ | ----- | ----------- | -------------- |
| 1 | Add Task | Create a new task | Task description |
| 2 | View Tasks | Display all tasks | None |
| 3 | Update Task | Modify task description | Task ID, new description |
| 4 | Delete Task | Remove a task | Task ID |
| 5 | Mark Task Complete | Set task status to complete | Task ID |
| 6 | Mark Task Incomplete | Set task status to incomplete | Task ID |
| 7 | Exit | Quit the application | None |

## Operation Flows

### 1. Add Task

**Flow**:
```
User selects option 1
  ↓
System prompts: "Enter task description:"
  ↓
User enters description
  ↓
System validates description
  ↓
If valid:
  - Task created with new ID
  - Success message displayed
  - Return to main menu
If invalid:
  - Error message displayed
  - Return to main menu (no retry prompt)
```

**Prompts**:
```
Enter task description: _
```

**Success Output**:
```
✅ Task added successfully (ID: 1)
```

**Error Outputs**:
```
❌ Error: Task description cannot be empty
```
```
❌ Error: Task description too long (501 chars, max 500)
```

**Examples**:

*Valid Input*:
```
Enter task description: Buy groceries

✅ Task added successfully (ID: 1)
```

*Invalid Input (Empty)*:
```
Enter task description:

❌ Error: Task description cannot be empty
```

*Invalid Input (Too Long)*:
```
Enter task description: [501-character string]

❌ Error: Task description too long (501 chars, max 500)
```

---

### 2. View Tasks

**Flow**:
```
User selects option 2
  ↓
System retrieves all tasks
  ↓
If tasks exist:
  - Display task table
  - Return to main menu
If no tasks:
  - Display empty message
  - Return to main menu
```

**Display Format (With Tasks)**:
```
========================================
              YOUR TASKS
========================================

ID | Status      | Description
---|-------------|------------------------------------
1  | Incomplete  | Buy groceries
2  | Complete    | ✓ Finish report
3  | Incomplete  | Call dentist

========================================
Total tasks: 3 (1 complete, 2 incomplete)
========================================
```

**Display Format (Empty List)**:
```
========================================
              YOUR TASKS
========================================

Your todo list is empty.
Add your first task using option 1!

========================================
```

**Field Specifications**:
- **ID**: Right-aligned integer
- **Status**: "Complete" or "Incomplete", "✓" symbol for complete
- **Description**: Left-aligned, truncated with "..." if > 50 chars

**Examples**:

*With Multiple Tasks*:
```
ID | Status      | Description
---|-------------|------------------------------------
1  | Complete    | ✓ Buy groceries
2  | Incomplete  | Finish quarterly report by Friday
3  | Incomplete  | Call dentist to reschedule appointment
4  | Complete    | ✓ Review pull requests

Total tasks: 4 (2 complete, 2 incomplete)
```

*With Long Description*:
```
ID | Status      | Description
---|-------------|------------------------------------
1  | Incomplete  | This is a very long task description that exceeds...
```

---

### 3. Update Task

**Flow**:
```
User selects option 3
  ↓
System prompts: "Enter task ID:"
  ↓
User enters ID
  ↓
System validates ID format
  ↓
If invalid format:
  - Error message
  - Return to main menu
If valid format:
  ↓
  System looks up task by ID
  ↓
  If task not found:
    - Error message
    - Return to main menu
  If task found:
    ↓
    System prompts: "Enter new description:"
    ↓
    User enters new description
    ↓
    System validates description
    ↓
    If valid:
      - Task updated
      - Success message
      - Return to main menu
    If invalid:
      - Error message
      - Return to main menu
```

**Prompts**:
```
Enter task ID: _
```
```
Enter new description: _
```

**Success Output**:
```
✅ Task 3 updated successfully
```

**Error Outputs**:
```
❌ Error: Invalid ID. Please enter a number.
```
```
❌ Error: Task ID 99 not found
```
```
❌ Error: Task description cannot be empty
```

**Examples**:

*Valid Update*:
```
Enter task ID: 1
Enter new description: Buy organic groceries

✅ Task 1 updated successfully
```

*Invalid ID (Non-numeric)*:
```
Enter task ID: abc

❌ Error: Invalid ID. Please enter a number.
```

*Invalid ID (Not Found)*:
```
Enter task ID: 99

❌ Error: Task ID 99 not found
```

*Invalid Description (Empty)*:
```
Enter task ID: 1
Enter new description:

❌ Error: Task description cannot be empty
```

---

### 4. Delete Task

**Flow**:
```
User selects option 4
  ↓
System prompts: "Enter task ID:"
  ↓
User enters ID
  ↓
System validates ID format
  ↓
If invalid format:
  - Error message
  - Return to main menu
If valid format:
  ↓
  System looks up task by ID
  ↓
  If task not found:
    - Error message
    - Return to main menu
  If task found:
    - Task deleted from list
    - Success message
    - Return to main menu
```

**Prompts**:
```
Enter task ID: _
```

**Success Output**:
```
✅ Task 3 deleted successfully
```

**Error Outputs**:
```
❌ Error: Invalid ID. Please enter a number.
```
```
❌ Error: Task ID 99 not found
```

**Examples**:

*Valid Deletion*:
```
Enter task ID: 2

✅ Task 2 deleted successfully
```

*Invalid ID (Not Found)*:
```
Enter task ID: 99

❌ Error: Task ID 99 not found
```

---

### 5. Mark Task Complete

**Flow**:
```
User selects option 5
  ↓
System prompts: "Enter task ID:"
  ↓
User enters ID
  ↓
System validates ID format
  ↓
If invalid format:
  - Error message
  - Return to main menu
If valid format:
  ↓
  System looks up task by ID
  ↓
  If task not found:
    - Error message
    - Return to main menu
  If task found:
    - Task marked complete (is_complete = True)
    - Success message
    - Return to main menu
```

**Prompts**:
```
Enter task ID: _
```

**Success Output**:
```
✅ Task 1 marked complete
```

**Error Outputs**:
```
❌ Error: Invalid ID. Please enter a number.
```
```
❌ Error: Task ID 99 not found
```

**Examples**:

*Valid Mark Complete*:
```
Enter task ID: 1

✅ Task 1 marked complete
```

*Already Complete (Idempotent)*:
```
Enter task ID: 1

✅ Task 1 marked complete
```

---

### 6. Mark Task Incomplete

**Flow**:
```
User selects option 6
  ↓
System prompts: "Enter task ID:"
  ↓
User enters ID
  ↓
System validates ID format
  ↓
If invalid format:
  - Error message
  - Return to main menu
If valid format:
  ↓
  System looks up task by ID
  ↓
  If task not found:
    - Error message
    - Return to main menu
  If task found:
    - Task marked incomplete (is_complete = False)
    - Success message
    - Return to main menu
```

**Prompts**:
```
Enter task ID: _
```

**Success Output**:
```
✅ Task 1 marked incomplete
```

**Error Outputs**:
```
❌ Error: Invalid ID. Please enter a number.
```
```
❌ Error: Task ID 99 not found
```

**Examples**:

*Valid Mark Incomplete*:
```
Enter task ID: 2

✅ Task 2 marked incomplete
```

*Already Incomplete (Idempotent)*:
```
Enter task ID: 3

✅ Task 3 marked incomplete
```

---

### 7. Exit

**Flow**:
```
User selects option 7
  ↓
System displays goodbye message
  ↓
Application terminates
  ↓
All data lost (in-memory only)
```

**Output**:
```
========================================
Thank you for using Todo List Manager!
All tasks have been cleared from memory.
========================================
```

## Input Validation

### Menu Choice Validation

**Valid Input**:
- Single digit 1-7
- Leading/trailing whitespace ignored

**Invalid Input Examples**:
| Input | Error Message |
| ----- | ------------- |
| `""` (empty) | `❌ Error: Invalid input. Please enter a number.` |
| `abc` | `❌ Error: Invalid input. Please enter a number.` |
| `0` | `❌ Error: Invalid choice. Please select 1-7.` |
| `8` | `❌ Error: Invalid choice. Please select 1-7.` |
| `1.5` | `❌ Error: Invalid input. Please enter a number.` |
| `-1` | `❌ Error: Invalid input. Please enter a number.` |

### Task ID Validation

**Valid Input**:
- Positive integer
- Leading/trailing whitespace ignored

**Invalid Input Examples**:
| Input | Error Message |
| ----- | ------------- |
| `""` (empty) | `❌ Error: Invalid ID. Please enter a number.` |
| `abc` | `❌ Error: Invalid ID. Please enter a number.` |
| `1.5` | `❌ Error: Invalid ID. Please enter a number.` |
| `-1` | `❌ Error: Invalid ID. Please enter a number.` |
| `0` | `❌ Error: Invalid ID. Please enter a number.` |
| `99` (doesn't exist) | `❌ Error: Task ID 99 not found` |

### Task Description Validation

**Valid Input**:
- Non-empty string after stripping whitespace
- 1-500 characters
- All Unicode characters allowed

**Invalid Input Examples**:
| Input | Error Message |
| ----- | ------------- |
| `""` (empty) | `❌ Error: Task description cannot be empty` |
| `"   "` (whitespace only) | `❌ Error: Task description cannot be empty` |
| 501-character string | `❌ Error: Task description too long (501 chars, max 500)` |

## Error Message Standards

### Format

```
❌ Error: [Clear description of what went wrong]
```

### Complete Error Message List

| Error Code | Trigger | Message |
| ---------- | ------- | ------- |
| E001 | Non-numeric menu choice | `Invalid input. Please enter a number.` |
| E002 | Menu choice out of range | `Invalid choice. Please select 1-7.` |
| E003 | Non-numeric task ID | `Invalid ID. Please enter a number.` |
| E004 | Task ID not found | `Task ID [ID] not found` |
| E005 | Empty task description | `Task description cannot be empty` |
| E006 | Task description too long | `Task description too long ([N] chars, max 500)` |

## Success Message Standards

### Format

```
✅ [Action] completed successfully
```

### Complete Success Message List

| Action | Message |
| ------ | ------- |
| Task added | `Task added successfully (ID: [ID])` |
| Task updated | `Task [ID] updated successfully` |
| Task deleted | `Task [ID] deleted successfully` |
| Task marked complete | `Task [ID] marked complete` |
| Task marked incomplete | `Task [ID] marked incomplete` |

## Display Constants

### Symbols

- Success: `✅`
- Complete task: `✓`
- Error: `❌`
- Incomplete task: ` ` (space)

### Table Formatting

- Column separator: `|`
- Header separator: `---|-------------|------------------------------------`
- Maximum description display width: 50 characters (truncate with `...`)

### Messages

- Empty list message: `"Your todo list is empty.\nAdd your first task using option 1!"`
- Task count format: `"Total tasks: [N] ([X] complete, [Y] incomplete)"`

## Edge Cases

| Scenario | Expected Behavior |
| -------- | ----------------- |
| First task added | Receives ID 1 |
| Task deleted, new task added | New task receives next sequential ID (no reuse) |
| Only task deleted | List becomes empty, next task receives next ID in sequence |
| Mark already-complete task complete | Success message, no state change (idempotent) |
| Mark already-incomplete task incomplete | Success message, no state change (idempotent) |
| View tasks with 0 tasks | Display empty list message |
| View tasks with 100 tasks | Display all 100 (no pagination in Phase I) |
| Update task with very long description | Truncate display in View Tasks, full text stored |
| Rapid consecutive operations | Each handled independently, no race conditions (single-threaded) |

## Performance Requirements

| Operation | Maximum Response Time | Notes |
| --------- | --------------------- | ----- |
| Display menu | Instant (<10ms) | Static text |
| Add task | <50ms | Append to list + increment counter |
| View tasks | <100ms for 1000 tasks | O(n) iteration + formatting |
| Update task | <100ms for 1000 tasks | O(n) lookup + update |
| Delete task | <100ms for 1000 tasks | O(n) lookup + removal |
| Mark complete/incomplete | <100ms for 1000 tasks | O(n) lookup + field update |

## Contract Compliance Checklist

- [x] All menu options defined with labels and descriptions
- [x] All operation flows documented step-by-step
- [x] All prompts specified verbatim
- [x] All success messages specified verbatim
- [x] All error messages specified verbatim
- [x] Input validation rules defined for all inputs
- [x] Display formats specified for all outputs
- [x] Edge cases identified and behaviors defined
- [x] Performance requirements specified
- [x] No ambiguities or NEEDS CLARIFICATION markers

**Status**: CLI interface contract complete and ready for implementation.
