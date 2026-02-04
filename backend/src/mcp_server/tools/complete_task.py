from mcp.server import Server
from pydantic import BaseModel, Field
from typing import Literal
from sqlmodel import Session
from src.models.task import TaskUpdate
from src.services.task_service import TaskService
from src.db.session import SessionLocal


class CompleteTaskRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user")
    task_id: int = Field(..., description="ID of the task to mark as completed")


class CompleteTaskResponse(BaseModel):
    task_id: int = Field(..., description="ID of the completed task")
    status: Literal["completed"] = Field(..., description="Status of the operation")
    title: str = Field(..., description="Title of the completed task")


async def complete_task_tool(server: Server):
    """Register the complete_task tool with the MCP server."""
    
    @server.tool(
        "complete_task",
        description="Marks a specific task as completed.",
        input_schema=CompleteTaskRequest.model_json_schema(),
    )
    async def handle_complete_task(request: CompleteTaskRequest) -> CompleteTaskResponse:
        # Create a database session
        db_session = SessionLocal()
        
        try:
            # Get the task to verify it belongs to the user
            task_service = TaskService(db_session)
            task = task_service.get_task_by_id(request.task_id)
            
            if not task:
                raise ValueError("Task not found")
                
            if task.user_id != request.user_id:
                raise ValueError("Unauthorized: Task does not belong to user")
                
            if task.completed:
                raise ValueError("Task is already completed")
            
            # Update the task to mark as completed
            task_update = TaskUpdate(completed=True)
            updated_task = task_service.update_task(request.task_id, task_update)
            
            if not updated_task:
                raise ValueError("Failed to update task")
            
            # Return the response
            return CompleteTaskResponse(
                task_id=updated_task.id,
                status="completed",
                title=updated_task.title
            )
        finally:
            db_session.close()