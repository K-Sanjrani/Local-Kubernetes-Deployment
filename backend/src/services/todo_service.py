from sqlmodel import Session, select
from typing import List, Optional
from ..models.todo import Todo, TodoCreate, TodoUpdate
from ..models.user import User
from fastapi import HTTPException, status

def create_todo(*, session: Session, todo_create: TodoCreate, user_id: str) -> Todo:
    import uuid
    # Convert the user_id string to UUID since the Todo model expects a UUID
    user_uuid = uuid.UUID(user_id)

    db_todo = Todo(
        title=todo_create.title,
        description=todo_create.description,
        due_date=todo_create.due_date,
        priority=todo_create.priority,
        user_id=user_uuid
    )

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo

def get_todos(*, session: Session, user_id: str) -> List[Todo]:
    import uuid
    try:
        # Convert the user_id string to UUID
        user_uuid = uuid.UUID(user_id)

        # Use SQLAlchemy's func to compare UUIDs properly
        todos = session.exec(select(Todo).where(Todo.user_id == user_uuid)).all()
        return todos
    except Exception as e:
        # Log the error and return empty list
        print(f"Error in get_todos: {e}")
        return []

def get_todo_by_id(*, session: Session, todo_id: str, user_id: str) -> Optional[Todo]:
    import uuid
    # Convert both IDs to UUIDs
    todo_uuid = uuid.UUID(todo_id)
    user_uuid = uuid.UUID(user_id)

    todo = session.get(Todo, todo_uuid)
    if not todo or todo.user_id != user_uuid:
        return None
    return todo

def update_todo(*, session: Session, todo_id: str, todo_update: TodoUpdate, user_id: str) -> Optional[Todo]:
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not db_todo:
        return None

    todo_data = todo_update.dict(exclude_unset=True)
    for key, value in todo_data.items():
        setattr(db_todo, key, value)

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo

def delete_todo(*, session: Session, todo_id: str, user_id: str) -> bool:
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not db_todo:
        return False

    session.delete(db_todo)
    session.commit()

    return True

def toggle_todo_completion(*, session: Session, todo_id: str, user_id: str) -> Optional[Todo]:
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not db_todo:
        return None

    db_todo.is_completed = not db_todo.is_completed
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo