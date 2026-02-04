from mcp.server import Server
from mcp.types import Tool, ToolCall, ToolResult
from pydantic import BaseModel, Field
from typing import Literal
from sqlmodel import Session, create_engine
from src.models.task import TaskCreate
from src.services.task_service import TaskService
from src.db.session import SessionLocal
import json


class AddTaskRequest(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user requesting the task addition")
    title: str = Field(..., description="Title of the task to be created")
    description: str = Field(None, description="Optional description of the task")


class AddTaskResponse(BaseModel):
    task_id: int = Field(..., description="ID of the newly created task")
    status: Literal["created"] = Field(..., description="Status of the operation")
    title: str = Field(..., description="Title of the created task")


async def add_task_tool(server: Server):
    """Register the add_task tool with the MCP server."""
    
    @server.tool(
        "add_task",
        description="Creates a new task based on user's natural language input.",
        input_schema=AddTaskRequest.model_json_schema(),
    )
    async def handle_add_task(request: AddTaskRequest) -> AddTaskResponse:
        # Create a database session
        db_session = SessionLocal()
        
        try:
            # Create the task using the service
            task_create = TaskCreate(
                title=request.title,
                description=request.description,
                user_id=request.user_id
            )
            
            task_service = TaskService(db_session)
            created_task = task_service.create_task(task_create)
            
            # Return the response
            return AddTaskResponse(
                task_id=created_task.id,
                status="created",
                title=created_task.title
            )
        finally:
            db_session.close()