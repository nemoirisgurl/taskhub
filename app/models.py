from sqlmodel import SQLModel, Field
from datetime import datetime, timezone

class Task(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(index=True, max_length=100)
    description: str | None = None
    priority: int = Field(default=1, ge=1)
    done: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))