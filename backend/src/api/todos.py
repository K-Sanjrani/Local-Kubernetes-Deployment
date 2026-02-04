from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
from ..db.database import get_session
from ..models.todo import Todo, TodoCreate, TodoUpdate
from ..models.user import User
from ..services.todo_service import (
    create_todo, get_todos, get_todo_by_id,
    update_todo, delete_todo, toggle_todo_completion
)
from ..services.auth_service import get_current_user

router = APIRouter(prefix="/todos", tags=["Todos"])

@router.get("/", response_model=List[Todo])
def read_todos(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get all todos for the current user"""
    return get_todos(session=session, user_id=current_user.id)

@router.post("/", response_model=Todo)
def create_todo_item(
    todo: TodoCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Create a new todo for the current user"""
    return create_todo(
        session=session,
        todo_create=todo,
        user_id=str(current_user.id)
    )

@router.get("/{todo_id}", response_model=Todo)
def read_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get a specific todo by ID"""
    db_todo = get_todo_by_id(
        session=session,
        todo_id=todo_id,
        user_id=str(current_user.id)
    )
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return db_todo

@router.put("/{todo_id}", response_model=Todo)
def update_todo_item(
    todo_id: str,
    todo_update: TodoUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Update a specific todo"""
    db_todo = update_todo(
        session=session,
        todo_id=todo_id,
        todo_update=todo_update,
        user_id=str(current_user.id)
    )
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return db_todo

@router.delete("/{todo_id}")
def delete_todo_item(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Delete a specific todo"""
    success = delete_todo(
        session=session,
        todo_id=todo_id,
        user_id=str(current_user.id)
    )
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return {"message": "Todo deleted successfully"}

@router.patch("/{todo_id}/toggle-complete", response_model=Todo)
def toggle_todo_complete(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Toggle the completion status of a specific todo"""
    db_todo = toggle_todo_completion(
        session=session,
        todo_id=todo_id,
        user_id=str(current_user.id)
    )
    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    return db_todo