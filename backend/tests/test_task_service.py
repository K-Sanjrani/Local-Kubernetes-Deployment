import pytest
from unittest.mock import MagicMock, patch
from sqlmodel import Session
from src.models.task import Task, TaskCreate
from src.services.task_service import TaskService


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    return MagicMock(spec=Session)


@pytest.fixture
def task_service(mock_db_session):
    """Create a TaskService instance with mocked dependencies."""
    return TaskService(db_session=mock_db_session)


def test_create_task(task_service, mock_db_session):
    """Test creating a task."""
    # Arrange
    task_create = TaskCreate(
        title="Test Task",
        description="Test Description",
        user_id="user123"
    )
    
    expected_task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        user_id="user123",
        completed=False
    )
    
    # Mock the database function
    with patch('src.services.task_service.db_create_task', return_value=expected_task):
        # Act
        result = task_service.create_task(task_create)
        
        # Assert
        assert result.id == 1
        assert result.title == "Test Task"
        assert result.description == "Test Description"
        assert result.user_id == "user123"
        assert result.completed is False


def test_get_task_by_id(task_service, mock_db_session):
    """Test getting a task by ID."""
    # Arrange
    task_id = 1
    expected_task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        user_id="user123",
        completed=False
    )
    
    # Mock the database function
    with patch('src.services.task_service.db_get_task_by_id', return_value=expected_task):
        # Act
        result = task_service.get_task_by_id(task_id)
        
        # Assert
        assert result == expected_task


def test_get_tasks_by_user(task_service, mock_db_session):
    """Test getting tasks by user."""
    # Arrange
    user_id = "user123"
    expected_tasks = [
        Task(id=1, title="Task 1", user_id=user_id, completed=False),
        Task(id=2, title="Task 2", user_id=user_id, completed=True)
    ]
    
    # Mock the database function
    with patch('src.services.task_service.db_get_tasks_by_user', return_value=expected_tasks):
        # Act
        result = task_service.get_tasks_by_user(user_id)
        
        # Assert
        assert len(result) == 2
        assert result[0].id == 1
        assert result[1].id == 2


def test_update_task(task_service, mock_db_session):
    """Test updating a task."""
    # Arrange
    task_id = 1
    task_update = MagicMock()
    expected_task = Task(
        id=1,
        title="Updated Task",
        description="Updated Description",
        user_id="user123",
        completed=True
    )
    
    # Mock the database function
    with patch('src.services.task_service.db_update_task', return_value=expected_task):
        # Act
        result = task_service.update_task(task_id, task_update)
        
        # Assert
        assert result == expected_task


def test_delete_task(task_service, mock_db_session):
    """Test deleting a task."""
    # Arrange
    task_id = 1
    
    # Mock the database function
    with patch('src.services.task_service.db_delete_task', return_value=True):
        # Act
        result = task_service.delete_task(task_id)
        
        # Assert
        assert result is True