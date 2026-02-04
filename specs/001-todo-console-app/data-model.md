# Data Model: Phase I - Todo Console Application

## Task Entity

### Attributes
- **id**: Integer (Unique identifier, auto-generated starting from 1)
- **description**: String (Text content of the task, non-empty)
- **status**: Enum (Values: "INCOMPLETE", "COMPLETE", default: "INCOMPLETE")

### Validation Rules
- ID must be unique within the application session
- Description must not be empty or contain only whitespace
- Status must be one of the allowed values

### State Transitions
- INCOMPLETE → COMPLETE (when user marks task as complete)
- COMPLETE → INCOMPLETE (when user marks task as incomplete)

## Data Storage Structure

### Task Repository
- **tasks**: List<Task> (ordered list of all tasks in creation order)
- **id_lookup**: Dict<int, Task> (dictionary mapping task IDs to Task objects for O(1) access)

### ID Generation
- **next_id**: Integer (counter for generating unique task IDs, starts at 1)