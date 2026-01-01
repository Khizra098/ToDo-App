from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from database.database import get_session
from models.todo import Todo
from models.user import User
from api.auth import verify_token
from pydantic import BaseModel

router = APIRouter()

class TodoCreate(BaseModel):
    title: str
    description: str = None
    completed: bool = False

class TodoUpdate(BaseModel):
    title: str = None
    description: str = None
    completed: bool = None

class TodoToggleComplete(BaseModel):
    completed: bool

@router.get("/", response_model=List[Todo])
async def get_todos(user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Retrieve all todos for the authenticated user"""
    statement = select(Todo).where(Todo.user_id == user_id)
    todos = session.exec(statement).all()
    return todos


@router.post("/", response_model=Todo)
async def create_todo(todo: TodoCreate, user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Create a new todo for the authenticated user"""
    if not todo.title or not todo.title.strip():
        raise HTTPException(status_code=400, detail="Title is required")

    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        user_id=user_id
    )
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo


@router.get("/{todo_id}", response_model=Todo)
async def get_todo(todo_id: int, user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Retrieve a specific todo for the authenticated user"""
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    db_todo = session.exec(statement).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo


@router.put("/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, todo: TodoUpdate, user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Update a specific todo for the authenticated user"""
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    db_todo = session.exec(statement).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Update fields that were provided
    if todo.title is not None:
        if not todo.title.strip():
            raise HTTPException(status_code=400, detail="Title cannot be empty")
        db_todo.title = todo.title
    if todo.description is not None:
        db_todo.description = todo.description
    if todo.completed is not None:
        db_todo.completed = todo.completed

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo


@router.patch("/{todo_id}/complete", response_model=Todo)
async def toggle_todo_complete(todo_id: int, toggle_data: TodoToggleComplete, user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Toggle completion status of a specific todo for the authenticated user"""
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    db_todo = session.exec(statement).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    db_todo.completed = toggle_data.completed

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo


@router.delete("/{todo_id}")
async def delete_todo(todo_id: int, user_id: str = Depends(verify_token), session: Session = Depends(get_session)):
    """Delete a specific todo for the authenticated user"""
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    db_todo = session.exec(statement).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    session.delete(db_todo)
    session.commit()
    return {"message": "Todo deleted successfully"}