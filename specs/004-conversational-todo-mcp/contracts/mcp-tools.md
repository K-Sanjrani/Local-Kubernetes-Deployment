# MCP Tool Contracts: Conversational Todo Management

## Overview
This document specifies the MCP (Model Context Protocol) tool contracts for the conversational Todo management system. These tools enable the AI agent to perform operations on tasks through standardized interfaces.

## add_task Tool

### Description
Creates a new task based on user's natural language input.

### Trigger Conditions
- User expresses desire to create/add/remember a task
- Examples: "Add a task to buy groceries", "I need to schedule a meeting", "Don't forget to call mom"

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "description": "Unique identifier of the user requesting the task addition"
    },
    "title": {
      "type": "string",
      "description": "Title of the task to be created"
    },
    "description": {
      "type": "string",
      "description": "Optional description of the task"
    }
  },
  "required": ["user_id", "title"]
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer",
      "description": "ID of the newly created task"
    },
    "status": {
      "type": "string",
      "enum": ["created"],
      "description": "Status of the operation"
    },
    "title": {
      "type": "string",
      "description": "Title of the created task"
    }
  },
  "required": ["task_id", "status", "title"]
}
```

### Error Handling
- If user_id is invalid, return error with message "Invalid user ID"
- If title is empty, return error with message "Task title cannot be empty"
- If database operation fails, return error with message "Failed to create task"

---

## list_tasks Tool

### Description
Retrieves a list of tasks for the specified user, optionally filtered by completion status.

### Trigger Conditions
- User wants to view/list/see their tasks
- Examples: "Show my tasks", "What do I have to do?", "List all completed tasks"

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "description": "Unique identifier of the user whose tasks to list"
    },
    "status": {
      "type": "string",
      "enum": ["all", "active", "completed"],
      "description": "Filter tasks by completion status (default: all)",
      "default": "all"
    }
  },
  "required": ["user_id"]
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "tasks": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "integer",
            "description": "Task ID"
          },
          "title": {
            "type": "string",
            "description": "Task title"
          },
          "description": {
            "type": "string",
            "description": "Task description"
          },
          "completed": {
            "type": "boolean",
            "description": "Whether the task is completed"
          }
        },
        "required": ["id", "title", "completed"]
      }
    }
  },
  "required": ["tasks"]
}
```

### Error Handling
- If user_id is invalid, return error with message "Invalid user ID"
- If database operation fails, return error with message "Failed to retrieve tasks"

---

## complete_task Tool

### Description
Marks a specific task as completed.

### Trigger Conditions
- User indicates a task is done/completed/finished
- Examples: "Mark my meeting as done", "I finished the homework", "Complete the grocery task"

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "description": "Unique identifier of the user"
    },
    "task_id": {
      "type": "integer",
      "description": "ID of the task to mark as completed"
    }
  },
  "required": ["user_id", "task_id"]
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer",
      "description": "ID of the completed task"
    },
    "status": {
      "type": "string",
      "enum": ["completed"],
      "description": "Status of the operation"
    },
    "title": {
      "type": "string",
      "description": "Title of the completed task"
    }
  },
  "required": ["task_id", "status", "title"]
}
```

### Error Handling
- If user_id is invalid, return error with message "Invalid user ID"
- If task_id does not exist, return error with message "Task not found"
- If task is already completed, return error with message "Task is already completed"
- If database operation fails, return error with message "Failed to complete task"

---

## delete_task Tool

### Description
Removes a specific task from the user's list.

### Trigger Conditions
- User wants to delete/remove/cancel a task
- Examples: "Delete my meeting", "Remove the homework task", "Cancel the grocery reminder"

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "description": "Unique identifier of the user"
    },
    "task_id": {
      "type": "integer",
      "description": "ID of the task to delete"
    }
  },
  "required": ["user_id", "task_id"]
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer",
      "description": "ID of the deleted task"
    },
    "status": {
      "type": "string",
      "enum": ["deleted"],
      "description": "Status of the operation"
    },
    "title": {
      "type": "string",
      "description": "Title of the deleted task"
    }
  },
  "required": ["task_id", "status", "title"]
}
```

### Error Handling
- If user_id is invalid, return error with message "Invalid user ID"
- If task_id does not exist, return error with message "Task not found"
- If database operation fails, return error with message "Failed to delete task"

---

## update_task Tool

### Description
Modifies an existing task's title or description.

### Trigger Conditions
- User wants to update/change/edit a task
- Examples: "Change my meeting title", "Update the homework description", "Rename the grocery task"

### Input Schema
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "description": "Unique identifier of the user"
    },
    "task_id": {
      "type": "integer",
      "description": "ID of the task to update"
    },
    "title": {
      "type": "string",
      "description": "New title for the task (optional)"
    },
    "description": {
      "type": "string",
      "description": "New description for the task (optional)"
    }
  },
  "required": ["user_id", "task_id"]
}
```

### Output Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "integer",
      "description": "ID of the updated task"
    },
    "status": {
      "type": "string",
      "enum": ["updated"],
      "description": "Status of the operation"
    },
    "title": {
      "type": "string",
      "description": "Current title of the updated task"
    }
  },
  "required": ["task_id", "status", "title"]
}
```

### Error Handling
- If user_id is invalid, return error with message "Invalid user ID"
- If task_id does not exist, return error with message "Task not found"
- If both title and description are omitted, return error with message "At least one field (title or description) must be provided for update"
- If database operation fails, return error with message "Failed to update task"