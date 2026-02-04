from mcp.server import Server
from pydantic import BaseModel, Field
from typing import Literal, List
from sqlmodel import Session
from src.services.task_service import TaskService
from src.db.session import SessionLocal


class ListTasksRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user whose tasks to list")
    status: Literal["all", "active", "completed"] = Field(
        "all", 
        description="Filter tasks by completion status (default: all)"
    )


class TaskItem(BaseModel):
    id: int = Field(..., description="Task ID")
    title: str = Field(..., description="Task title")
    description: str = Field(None, description="Task description")
    completed: bool = Field(..., description="Whether the task is completed")


class ListTasksResponse(BaseModel):
    tasks: List[TaskItem] = Field(..., description="List of tasks")


async def list_tasks_tool(server: Server):
    """Register the list_tasks tool with the MCP server."""
    
    @server.tool(
        "list_tasks",
        description="Retrieves a list of tasks for the specified user, optionally filtered by completion status.",
        input_schema=ListTasksRequest.model_json_schema(),
    )
    async def handle_list_tasks(request: ListTasksRequest) -> ListTasksResponse:
        # Create a database session
        db_session = SessionLocal()
        
        try:
            # Get tasks using the service
            task_service = TaskService(db_session)
            tasks = task_service.get_tasks_by_user(
                user_id=request.user_id,
                status=request.status if request.status != "all" else None
            )
            
            # Convert to response format
            task_items = [
                TaskItem(
                    id=task.id,
                    title=task.title,
                    description=task.description,
                    completed=task.completed
                )
                for task in tasks
            ]
            
            # Return the response
            return ListTasksResponse(tasks=task_items)
        finally:
            db_session.close()