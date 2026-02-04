from typing import List, Optional
from sqlmodel import Session
from src.models.task import Task, TaskCreate, TaskUpdate
from src.db.utils import (
    create_task as db_create_task,
    get_task_by_id as db_get_task_by_id,
    get_tasks_by_user as db_get_tasks_by_user,
    update_task as db_update_task,
    delete_task as db_delete_task
)


class TaskService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def create_task(self, task_create: TaskCreate) -> Task:
        """Create a new task."""
        return db_create_task(self.db_session, task_create)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return db_get_task_by_id(self.db_session, task_id)

    def get_tasks_by_user(
        self, 
        user_id: str, 
        skip: int = 0, 
        limit: int = 100,
        status: Optional[str] = None
    ) -> List[Task]:
        """Get all tasks for a specific user."""
        return db_get_tasks_by_user(self.db_session, user_id, skip, limit, status)

    def update_task(self, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
        """Update a task."""
        return db_update_task(self.db_session, task_id, task_update)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task."""
        return db_delete_task(self.db_session, task_id)