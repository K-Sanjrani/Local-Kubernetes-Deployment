"""
Main CLI interface for the Todo Console Application.
Implements a menu-driven interface for managing tasks.
"""
import sys
from typing import Optional
from enum import Enum

from ..services.task_service import TaskService
from ..models.task import TaskStatus
from ..exceptions import TaskNotFoundError, InvalidTaskDescriptionError


class MenuOption(Enum):
    """Enumeration for menu options."""
    ADD_TASK = "1"
    VIEW_TASKS = "2"
    UPDATE_TASK = "3"
    DELETE_TASK = "4"
    MARK_COMPLETE = "5"
    MARK_INCOMPLETE = "6"
    EXIT = "7"


def display_menu():
    """Display the main menu options to the user."""
    print("\n" + "="*40)
    print("TODO CONSOLE APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("="*40)


def get_user_choice() -> MenuOption:
    """
    Get and validate user's menu choice.
    
    Returns:
        MenuOption: The selected menu option
    """
    while True:
        choice = input("Enter your choice (1-7): ").strip()
        try:
            return MenuOption(choice)
        except ValueError:
            print("Invalid choice. Please enter a number between 1 and 7.")


def add_task():
    """Handle adding a new task."""
    try:
        description = input("Enter task description: ").strip()
        task = TaskService.add_task(description)
        print(f"Task added successfully with ID {task.id}: {task.description}")
    except InvalidTaskDescriptionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")


def view_tasks():
    """Handle viewing all tasks."""
    tasks = TaskService.get_all_tasks()
    
    if not tasks:
        print("\nNo tasks found.")
        return
    
    print("\nYour Tasks:")
    print("-" * 50)
    for task in tasks:
        print(f"{task}")


def update_task():
    """Handle updating a task's description."""
    try:
        task_id = int(input("Enter task ID to update: "))
        new_description = input("Enter new description: ").strip()
        
        task = TaskService.update_task(task_id, new_description)
        print(f"Task {task.id} updated successfully: {task.description}")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except InvalidTaskDescriptionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")


def delete_task():
    """Handle deleting a task."""
    try:
        task_id = int(input("Enter task ID to delete: "))
        TaskService.delete_task(task_id)
        print(f"Task {task_id} deleted successfully.")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")


def mark_task_complete():
    """Handle marking a task as complete."""
    try:
        task_id = int(input("Enter task ID to mark as complete: "))
        task = TaskService.mark_task_status(task_id, TaskStatus.COMPLETE)
        print(f"Task {task.id} marked as complete: {task.description}")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")


def mark_task_incomplete():
    """Handle marking a task as incomplete."""
    try:
        task_id = int(input("Enter task ID to mark as incomplete: "))
        task = TaskService.mark_task_status(task_id, TaskStatus.INCOMPLETE)
        print(f"Task {task.id} marked as incomplete: {task.description}")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")


def main():
    """Main application loop."""
    print("Welcome to the Todo Console Application!")
    
    while True:
        display_menu()
        
        try:
            choice = get_user_choice()
            
            if choice == MenuOption.ADD_TASK:
                add_task()
            elif choice == MenuOption.VIEW_TASKS:
                view_tasks()
            elif choice == MenuOption.UPDATE_TASK:
                update_task()
            elif choice == MenuOption.DELETE_TASK:
                delete_task()
            elif choice == MenuOption.MARK_COMPLETE:
                mark_task_complete()
            elif choice == MenuOption.MARK_INCOMPLETE:
                mark_task_incomplete()
            elif choice == MenuOption.EXIT:
                print("Thank you for using the Todo Console Application. Goodbye!")
                sys.exit(0)
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()