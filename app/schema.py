from pydantic import BaseModel, EmailStr, Field

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    priority: int = Field(default=1, ge=1, le=5)
    
class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    priority: int = Field(default=1, ge=1, le=5)
    done: bool = Field(default=False)
    
class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None
    priority: int
    done: bool
    
class TaskLockedError(Exception):
    error_id: str
    message: str

class TaskPage(BaseModel):
    items: list[TaskRead]
    total: int
    page: int
    size: int
    
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)
    
class UserRead(BaseModel):
    id: int
    email: EmailStr
    role: str