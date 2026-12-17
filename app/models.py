from sqlmodel import SQLModel, Field
from datetime import datetime, timezone

class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    role: str = Field(default="user", index=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int | None = Field(default=None, foreign_key="user.id", index=True)
    title: str = Field(index=True, max_length=100)
    description: str | None = None
    priority: int = Field(default=1, ge=1, le=5)
    done: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

