from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
from sqlalchemy import Column, String, Text

class Todo(SQLModel, table=True):
    __tablename__ = "todo"

    id: int = Field(default=None, primary_key=True)
    title: str = Field(sa_column=Column(String, nullable=False))
    description: Optional[str] = Field(default=None, sa_column=Column(Text))
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: str = Field(foreign_key="user.id", ondelete="CASCADE")

    # Relationship - we'll define this differently to avoid circular imports
    # user: Optional[User] = Relationship(back_populates="todos")