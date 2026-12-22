from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, col, select
from app.deps import pagination, rate_limit, get_current_user
import app.services.task_service as task_service
from app.schema import TaskCreate, TaskUpdate, TaskRead
from app.database import get_session

router = APIRouter(prefix="/tasks", tags=["tasks"], dependencies=[Depends(rate_limit)])

@router.get("", response_model=list[TaskRead])
def list_tasks(page: dict = Depends(pagination), size: int | None = Query(default=None), priority: int | None = Query(default=None), done: bool | None = Query(default=None), user_id: int = Depends(get_current_user), session: Session = Depends(get_session), q = None ):
    return task_service.list_tasks(session, user_id=user_id, **page)

@router.post("", response_model=TaskRead, status_code=201, tags=["tasks"], summary="Create a new task", responses={409: {"description": "Task with this title already exists"}})
def create_task(task_create: TaskCreate, user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    return task_service.create_task(session, task_create, user_id)

@router.get("", response_model=list[TaskRead], tags=["tasks"], summary="Get all tasks with title, done and limit", responses={404: {"description": "No tasks found"}})
def get_tasks(done: bool | None = None, limit: int | None = Query(default=None), title: str | None = Query(default=None), user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    return task_service.list_tasks(session, done=done, limit=limit, title=title, user_id=user_id)

@router.get("/{task_id}", response_model=TaskRead, tags=["tasks"], summary="Get a task by ID", responses={404: {"description": "Task not found"}})
def get_task(task_id: int, user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    task = task_service.get_task_by_id(session, task_id, user_id)
    return task

@router.put("/{task_id}", response_model=TaskRead, tags=["tasks"], summary="Update a task by ID", responses={404: {"description": "Task not found"}})
def update_task(task_id: int, task_update: TaskCreate, user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    return task_service.replace_task(session, task_id, task_update, user_id)

@router.delete("/{task_id}", status_code=204, tags=["tasks"], summary="Delete a task by ID", responses={404: {"description": "Task not found"}})
def delete_task(task_id: int, user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    task_service.delete_task(session, task_id, user_id)
    return {"message": "Task deleted"}

@router.patch("/{task_id}", response_model=TaskRead, tags=["tasks"], summary="Partially update a task by ID", responses={404: {"description": "Task not found"}})
def patch_task(task_id: int, task_update: TaskUpdate, user_id: int = Depends(get_current_user), session: Session = Depends(get_session)):
    return task_service.patch_task(session, task_id, task_update, user_id)