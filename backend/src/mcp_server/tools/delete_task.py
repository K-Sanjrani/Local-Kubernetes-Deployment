from mcp.server import Server
from pydantic import BaseModel, Field
from typing import Literal
from sqlmodel import Session
from src.services.task_service import TaskService
from src.db.session import SessionLocal


class DeleteTaskRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user")
    task_id: int = Field(..., description="ID of the task to delete")


class DeleteTaskResponse(BaseModel):
    task_id: int = Field(..., description="ID of the deleted task")
    status: Literal["deleted"] = Field(..., description="Status of the operation")
    title: str = Field(..., description="Title of the deleted task")


async def delete_task_tool(server: Server):
    """Register the delete_task tool with the MCP server."""
    
    @server.tool(
        "delete_task",
        description="Removes a specific task from the user's list.",
        input_schema=DeleteTaskRequest.model_json_schema(),
    )
    async def handle_delete_task(request: DeleteTaskRequest) -> DeleteTaskResponse:
        # Create a database session
        db_session = SessionLocal()
        
        try:
            # Get the task to verify it belongs to the user and get its title
            task_service = TaskService(db_session)
            task = task_service.get_task_by_id(request.task_id)
            
            if not task:
                raise ValueError("Task not found")
                
            if task.user_id != request.user_id:
                raise ValueError("Unauthorized: Task does not belong to user")
            
            # Get the title before deletion
            task_title = task.title
            
            # Delete the task
            success = task_service.delete_task(request.task_id)
            
            if not success:
                raise ValueError("Failed to delete task")
            
            # Return the response
            return DeleteTaskResponse(
                task_id=request.task_id,
                status="deleted",
                title=task_title
            )
        finally:
            db_session.close()