# Data Model: Phase II Full-Stack Todo Application

**Feature**: 002-phase2-fullstack-todo
**Date**: 2026-01-14

## Entity: User

Represents a registered user account with authentication credentials.

### Fields:
- `id` (UUID/Integer): Unique identifier for the user
- `email` (String): User's email address (unique, required, validated)
- `password_hash` (String): Hashed password for authentication
- `first_name` (String, optional): User's first name
- `last_name` (String, optional): User's last name
- `created_at` (DateTime): Timestamp when the user account was created
- `updated_at` (DateTime): Timestamp when the user account was last updated
- `is_active` (Boolean): Whether the account is active (default: true)

### Relationships:
- One-to-many with Todo (one user can have many todos)

### Validation Rules:
- Email must be a valid email format
- Email must be unique across all users
- Password must meet minimum security requirements (length, complexity)
- Email and password are required for account creation

## Entity: Todo

Represents a todo item with content, completion status, and owner reference.

### Fields:
- `id` (UUID/Integer): Unique identifier for the todo
- `title` (String): Title or content of the todo (required)
- `description` (Text, optional): Detailed description of the todo
- `is_completed` (Boolean): Whether the todo is completed (default: false)
- `created_at` (DateTime): Timestamp when the todo was created
- `updated_at` (DateTime): Timestamp when the todo was last updated
- `due_date` (DateTime, optional): Optional deadline for the todo
- `priority` (Enum: low, medium, high): Priority level of the todo (default: medium)
- `user_id` (Foreign Key): Reference to the user who owns this todo

### Relationships:
- Many-to-one with User (many todos belong to one user)

### Validation Rules:
- Title is required and must not be empty
- Title must not exceed 255 characters
- Description, if provided, must not exceed 1000 characters
- User_id must reference an existing user
- Priority must be one of the allowed values (low, medium, high)

### State Transitions:
- `is_completed` can transition from `false` to `true` (marking complete)
- `is_completed` can transition from `true` to `false` (marking incomplete)

## Database Schema Considerations

### Indexes:
- Index on `users.email` for efficient authentication lookups
- Index on `todos.user_id` for efficient retrieval of user-specific todos
- Index on `todos.is_completed` for filtering completed/incomplete todos
- Composite index on `(user_id, is_completed)` for efficient queries combining both filters

### Constraints:
- Foreign key constraint on `todos.user_id` referencing `users.id`
- Unique constraint on `users.email`
- Check constraint on `todos.priority` to ensure valid enum values