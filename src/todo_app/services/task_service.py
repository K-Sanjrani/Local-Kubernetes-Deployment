"""
Task service for managing tasks in the Todo Console Application.
This service handles all business logic related to tasks.
"""
from typing import List
from ..models.task import Task, TaskStatus, tasks, id_lookup
from ..exceptions import TaskNotFoundError, InvalidTaskDescriptionError, InvalidTaskIdError


# Global variable for ID generation
next_id: int = 1


class TaskService:
    """Service class for managing tasks with business logic."""

    @staticmethod
    def get_all_tasks() -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List[Task]: A list of all tasks
        """
        return tasks.copy()

    @staticmethod
    def add_task(description: str) -> Task:
        """
        Add a new task to the system.

        Args:
            description (str): Description of the task

        Returns:
            Task: The newly created task

        Raises:
            InvalidTaskDescriptionError: If the description is empty or contains only whitespace
        """
        global next_id

        if not description or not description.strip():
            raise InvalidTaskDescriptionError("Task description cannot be empty or contain only whitespace")

        # Create the new task with the current next_id
        new_task = Task(task_id=next_id, description=description, status=TaskStatus.INCOMPLETE)

        # Add to the lists
        tasks.append(new_task)
        id_lookup[next_id] = new_task

        # Increment the ID counter for the next task
        next_id += 1

        return new_task

    @staticmethod
    def update_task(task_id: int, new_description: str) -> Task:
        """
        Update the description of an existing task.

        Args:
            task_id (int): ID of the task to update
            new_description (str): New description for the task

        Returns:
            Task: The updated task

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            InvalidTaskDescriptionError: If the new description is empty or contains only whitespace
        """
        if task_id not in id_lookup:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        if not new_description or not new_description.strip():
            raise InvalidTaskDescriptionError("Task description cannot be empty or contain only whitespace")

        task = id_lookup[task_id]
        task.description = new_description.strip()

        return task

    @staticmethod
    def delete_task(task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in id_lookup:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        task = id_lookup[task_id]

        # Remove from the tasks list
        tasks.remove(task)

        # Remove from the ID lookup
        del id_lookup[task_id]

        return True

    @staticmethod
    def mark_task_status(task_id: int, status: TaskStatus) -> Task:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id (int): ID of the task to update
            status (TaskStatus): New status for the task

        Returns:
            Task: The updated task

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in id_lookup:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        task = id_lookup[task_id]
        task.status = status

        return task