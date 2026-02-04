# Data Model: Conversational Todo Management

## Overview
This document defines the data models for the AI-powered conversational Todo management system.

## Entity Models

### Task
Represents a user's to-do item with properties like title, description, completion status, and timestamps.

```python
class Task(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)  # Using string for user identifier
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

**Fields**:
- `id`: Primary key, auto-incrementing integer
- `user_id`: Foreign key reference to user, indexed for performance
- `title`: Required task title
- `description`: Optional task description
- `completed`: Boolean flag indicating completion status (default: False)
- `created_at`: Timestamp when task was created
- `updated_at`: Timestamp when task was last updated

**Validation Rules**:
- Title must not be empty
- User_id must correspond to an existing user
- Prevent duplicate tasks with identical titles for the same user

### Conversation
Represents a sequence of interactions between a user and the AI agent.

```python
class Conversation(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

**Fields**:
- `id`: Primary key, auto-incrementing integer
- `user_id`: Foreign key reference to user, indexed for performance
- `created_at`: Timestamp when conversation was initiated
- `updated_at`: Timestamp when conversation was last updated

**Validation Rules**:
- User_id must correspond to an existing user
- Each user can have multiple conversations

### Message
Represents individual exchanges within a conversation, including both user inputs and AI responses.

```python
class Message(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    conversation_id: int = Field(foreign_key="conversation.id")
    user_id: str
    role: str = Field(regex="^(user|assistant)$")  # Enum equivalent in SQLModel
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

**Fields**:
- `id`: Primary key, auto-incrementing integer
- `conversation_id`: Foreign key reference to Conversation
- `user_id`: Reference to the user who sent the message
- `role`: Role of the message sender ('user' or 'assistant')
- `content`: Text content of the message
- `created_at`: Timestamp when message was created

**Validation Rules**:
- conversation_id must correspond to an existing conversation
- role must be either 'user' or 'assistant'
- content must not be empty

## Relationships

### Task ↔ User
- Many tasks belong to one user
- Foreign key: Task.user_id → User.id (assumed User model exists)

### Conversation ↔ User
- Many conversations belong to one user
- Foreign key: Conversation.user_id → User.id (assumed User model exists)

### Message ↔ Conversation
- Many messages belong to one conversation
- Foreign key: Message.conversation_id → Conversation.id

### Message ↔ User
- Many messages belong to one user (sender)
- Foreign key: Message.user_id → User.id (assumed User model exists)

## Indexes

1. Task.user_id: For efficient retrieval of user's tasks
2. Conversation.user_id: For efficient retrieval of user's conversations
3. Message.conversation_id: For efficient retrieval of messages in a conversation
4. Message.created_at: For chronological ordering of messages

## State Transitions

### Task State Transitions
- `active` → `completed`: When task is marked as done via complete_task MCP tool
- `completed` → `active`: When task is reopened via update_task MCP tool

### Conversation State Transitions
- `initiated` → `active`: When first message is added to conversation
- `active` → `archived`: When conversation is closed (optional future enhancement)

## Constraints

1. **Data Isolation**: Users can only access their own tasks, conversations, and messages
2. **Referential Integrity**: All foreign key relationships are enforced by the database
3. **Timestamp Consistency**: updated_at timestamp is updated whenever a record is modified
4. **Role Validation**: Message roles are restricted to 'user' or 'assistant'