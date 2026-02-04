"""
Task data model and in-memory storage for the Todo Console Application.
"""
from enum import Enum
from typing import List, Dict


class TaskStatus(Enum):
    """Enumeration for task status values."""
    INCOMPLETE = "INCOMPLETE"
    COMPLETE = "COMPLETE"


class Task:
    """Represents a single task with ID, description, and status."""

    def __init__(self, task_id: int, description: str, status: TaskStatus = TaskStatus.INCOMPLETE):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            status (TaskStatus): Status of the task, defaults to INCOMPLETE
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        self.id = task_id
        self.description = description.strip()
        self.status = status

    def __repr__(self):
        """String representation of the task."""
        return f"Task(id={self.id}, description='{self.description}', status={self.status.value})"

    def __str__(self):
        """Human-readable string representation of the task."""
        status_str = "✓" if self.status == TaskStatus.COMPLETE else "○"
        return f"[{status_str}] {self.id}. {self.description}"


# In-memory storage for tasks
tasks: List[Task] = []
id_lookup: Dict[int, Task] = {}