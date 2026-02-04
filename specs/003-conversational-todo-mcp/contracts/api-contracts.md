# API Contracts: Conversational Todo Management

## MCP Tool Contracts

### add_task
**Trigger**: create/add/remember
**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "title": {"type": "string"},
    "description": {"type": "string", "nullable": true}
  },
  "required": ["user_id", "title"]
}
```
**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {"type": "integer"},
    "status": {"type": "string", "enum": ["created"]},
    "title": {"type": "string"}
  },
  "required": ["task_id", "status", "title"]
}
```

### list_tasks
**Trigger**: list/show/see
**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "status": {"type": "string", "enum": ["pending", "completed"], "nullable": true}
  },
  "required": ["user_id"]
}
```
**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "tasks": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {"type": "integer"},
          "title": {"type": "string"},
          "description": {"type": "string", "nullable": true},
          "completed": {"type": "boolean"},
          "created_at": {"type": "string", "format": "date-time"},
          "updated_at": {"type": "string", "format": "date-time"}
        },
        "required": ["id", "title", "completed", "created_at", "updated_at"]
      }
    }
  },
  "required": ["tasks"]
}
```

### complete_task
**Trigger**: done/complete/finished
**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "task_id": {"type": "integer"}
  },
  "required": ["user_id", "task_id"]
}
```
**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {"type": "integer"},
    "status": {"type": "string", "enum": ["completed"]},
    "title": {"type": "string"}
  },
  "required": ["task_id", "status", "title"]
}
```

### delete_task
**Trigger**: delete/remove/cancel
**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "task_id": {"type": "integer"}
  },
  "required": ["user_id", "task_id"]
}
```
**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {"type": "integer"},
    "status": {"type": "string", "enum": ["deleted"]},
    "title": {"type": "string"}
  },
  "required": ["task_id", "status", "title"]
}
```

### update_task
**Trigger**: update/change/rename
**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "task_id": {"type": "integer"},
    "title": {"type": "string", "nullable": true},
    "description": {"type": "string", "nullable": true}
  },
  "required": ["user_id", "task_id"]
}
```
**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {"type": "integer"},
    "status": {"type": "string", "enum": ["updated"]},
    "title": {"type": "string"}
  },
  "required": ["task_id", "status", "title"]
}
```

## Chat API Contract

### POST /api/{user_id}/chat
**Description**: Endpoint to handle chat interactions with the AI agent

**Request Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {"type": "string"},
    "message": {"type": "string"},
    "conversation_id": {"type": "integer", "nullable": true}
  },
  "required": ["user_id", "message"]
}
```

**Response Schema**:
```json
{
  "type": "object",
  "properties": {
    "response": {"type": "string"},
    "tool_calls": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "arguments": {"type": "object"}
        },
        "required": ["name", "arguments"]
      }
    },
    "conversation_id": {"type": "integer"}
  },
  "required": ["response", "tool_calls", "conversation_id"]
}
```