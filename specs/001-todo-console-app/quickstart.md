# Quickstart Guide: Phase I - Todo Console Application

## Running the Application

1. Ensure Python 3.8+ is installed on your system
2. Navigate to the project root directory
3. Run the application:
   ```bash
   python -m src.todo_app.cli.main
   ```

## Using the Application

When the application starts, you'll see a menu with the following options:

1. **Add Task**: Enter a description for the new task
2. **View Task List**: Display all tasks with their IDs and completion status
3. **Update Task**: Enter the task ID and new description
4. **Delete Task**: Enter the task ID to remove
5. **Mark Task Complete/Incomplete**: Enter the task ID and select status
6. **Exit**: Quit the application

## Example Workflow

1. Start the application
2. Select "Add Task" and enter "Buy groceries"
3. Select "View Task List" to see your task with ID 1
4. Select "Mark Task Complete" and enter ID 1
5. Select "View Task List" to confirm the status change
6. Select "Exit" to quit

## Error Handling

- If you enter an invalid task ID, the application will show an error message
- If you try to add a task with an empty description, the application will show an error message
- If you try to perform operations on an empty task list, the application will notify you