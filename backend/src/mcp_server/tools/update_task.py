from mcp.server import Server
from pydantic import BaseModel, Field
from typing import Literal, Optional
from sqlmodel import Session
from src.models.task import TaskUpdate
from src.services.task_service import TaskService
from src.db.session import SessionLocal


class UpdateTaskRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user")
    task_id: int = Field(..., description="ID of the task to update")
    title: Optional[str] = Field(None, description="New title for the task (optional)")
    description: Optional[str] = Field(None, description="New description for the task (optional)")


class UpdateTaskResponse(BaseModel):
    task_id: int = Field(..., description="ID of the updated task")
    status: Literal["updated"] = Field(..., description="Status of the operation")
    title: str = Field(..., description="Current title of the updated task")


async def update_task_tool(server: Server):
    """Register the update_task tool with the MCP server."""
    
    @server.tool(
        "update_task",
        description="Modifies an existing task's title or description.",
        input_schema=UpdateTaskRequest.model_json_schema(),
    )
    async def handle_update_task(request: UpdateTaskRequest) -> UpdateTaskResponse:
        # Create a database session
        db_session = SessionLocal()
        
        try:
            # Check if at least one field is provided for update
            if request.title is None and request.description is None:
                raise ValueError("At least one field (title or description) must be provided for update")
            
            # Get the task to verify it belongs to the user
            task_service = TaskService(db_session)
            task = task_service.get_task_by_id(request.task_id)
            
            if not task:
                raise ValueError("Task not found")
                
            if task.user_id != request.user_id:
                raise ValueError("Unauthorized: Task does not belong to user")
            
            # Prepare the update data
            task_update = TaskUpdate(
                title=request.title,
                description=request.description
            )
            
            # Update the task
            updated_task = task_service.update_task(request.task_id, task_update)
            
            if not updated_task:
                raise ValueError("Failed to update task")
            
            # Return the response
            return UpdateTaskResponse(
                task_id=updated_task.id,
                status="updated",
                title=updated_task.title
            )
        finally:
            db_session.close()