from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, col, select

from app.database import get_session
from app.deps import pagination, require_admin
from app.models import User, Task
from app.schema import UserRead, TaskRead
from app.services import task_service

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])

@router.get("/tasks", response_model=list[TaskRead])
def list_all_tasks(page: dict = Depends(pagination), session: Session = Depends(get_session), user_id: int | None = Query(default=None), done: bool | None = None):
    return task_service.list_tasks(session, user_id, page["skip"])