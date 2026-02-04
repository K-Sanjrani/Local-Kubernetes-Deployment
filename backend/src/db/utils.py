from sqlmodel import Session, select, func
from typing import List, Optional
from src.models.task import Task, TaskCreate, TaskUpdate
from src.models.conversation import Conversation, ConversationCreate
from src.models.message import Message, MessageCreate


def create_task(db_session: Session, task: TaskCreate) -> Task:
    """Create a new task in the database."""
    db_task = Task.from_orm(task) if hasattr(Task, 'from_orm') else Task(**task.dict())
    db_session.add(db_task)
    db_session.commit()
    db_session.refresh(db_task)
    return db_task


def get_task_by_id(db_session: Session, task_id: int) -> Optional[Task]:
    """Retrieve a task by its ID."""
    return db_session.get(Task, task_id)


def get_tasks_by_user(
    db_session: Session, 
    user_id: str, 
    skip: int = 0, 
    limit: int = 100,
    status: Optional[str] = None
) -> List[Task]:
    """Retrieve tasks for a specific user with optional filtering."""
    query = select(Task).where(Task.user_id == user_id)
    
    if status:
        if status == "active":
            query = query.where(Task.completed == False)
        elif status == "completed":
            query = query.where(Task.completed == True)
    
    query = query.offset(skip).limit(limit)
    return db_session.exec(query).all()


def update_task(db_session: Session, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
    """Update a task with the provided values."""
    db_task = db_session.get(Task, task_id)
    if db_task:
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)
        
        db_session.add(db_task)
        db_session.commit()
        db_session.refresh(db_task)
        return db_task
    return None


def delete_task(db_session: Session, task_id: int) -> bool:
    """Delete a task by its ID."""
    db_task = db_session.get(Task, task_id)
    if db_task:
        db_session.delete(db_task)
        db_session.commit()
        return True
    return False


def create_conversation(db_session: Session, conversation: ConversationCreate) -> Conversation:
    """Create a new conversation in the database."""
    db_conversation = Conversation.from_orm(conversation) if hasattr(Conversation, 'from_orm') else Conversation(**conversation.dict())
    db_session.add(db_conversation)
    db_session.commit()
    db_session.refresh(db_conversation)
    return db_conversation


def get_conversation_by_id(db_session: Session, conversation_id: int) -> Optional[Conversation]:
    """Retrieve a conversation by its ID."""
    return db_session.get(Conversation, conversation_id)


def create_message(db_session: Session, message: MessageCreate) -> Message:
    """Create a new message in the database."""
    db_message = Message.from_orm(message) if hasattr(Message, 'from_orm') else Message(**message.dict())
    db_session.add(db_message)
    db_session.commit()
    db_session.refresh(db_message)
    return db_message


def get_messages_by_conversation(
    db_session: Session, 
    conversation_id: int, 
    skip: int = 0, 
    limit: int = 100
) -> List[Message]:
    """Retrieve messages for a specific conversation."""
    query = select(Message).where(Message.conversation_id == conversation_id)
    query = query.order_by(Message.created_at.asc()).offset(skip).limit(limit)
    return db_session.exec(query).all()