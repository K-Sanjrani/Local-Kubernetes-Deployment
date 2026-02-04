# Data Model Specification: Conversational Todo Management

## Entity: Task

**Description**: Represents a user's to-do item with properties like title, description, completion status, and timestamps

**Fields**:
- id (int, PK): Unique identifier for the task
- user_id (string, indexed): Identifier linking the task to a specific user
- title (string): Brief title of the task
- description (string, nullable): Detailed description of the task
- completed (bool, default false): Status indicating if the task is completed
- created_at (datetime): Timestamp when the task was created
- updated_at (datetime): Timestamp when the task was last updated

**Validation Rules**:
- title must not be empty
- user_id must be valid and exist in the users table
- created_at must be in the past
- updated_at must be >= created_at

**State Transitions**:
- pending → completed: When task is marked as done
- completed → pending: When task is marked as undone

## Entity: Conversation

**Description**: Represents a sequence of interactions between a user and the AI agent

**Fields**:
- id (int, PK): Unique identifier for the conversation
- user_id (string, indexed): Identifier linking the conversation to a specific user
- created_at (datetime): Timestamp when the conversation was started
- updated_at (datetime): Timestamp when the conversation was last updated

**Validation Rules**:
- user_id must be valid and exist in the users table
- created_at must be in the past
- updated_at must be >= created_at

## Entity: Message

**Description**: Represents individual exchanges within a conversation, including both user inputs and AI responses

**Fields**:
- id (int, PK): Unique identifier for the message
- conversation_id (int, FK): Reference to the conversation this message belongs to
- user_id (string): Identifier of the user who sent the message
- role (enum: user | assistant): Indicates whether the message is from user or assistant
- content (text): The actual content of the message
- created_at (datetime): Timestamp when the message was created

**Validation Rules**:
- conversation_id must reference an existing conversation
- user_id must be valid and exist in the users table
- role must be either 'user' or 'assistant'
- content must not be empty
- created_at must be in the past

## Relationships

- Conversation (1) → Messages (Many): A conversation contains many messages
- User (1) → Conversations (Many): A user can have many conversations
- User (1) → Tasks (Many): A user can have many tasks
- Conversation (Many) → Tasks (Many): Tasks can be referenced in multiple conversations through messages