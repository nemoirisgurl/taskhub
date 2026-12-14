from fastapi import HTTPException, status
from sqlmodel import Session, col, select
from app.models import Task

def get_task_by_id(session: Session, task_id: int) -> Task | None:
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task

def list_tasks(session: Session, skip: int = 0, limit: int = 20, title: str | None = None, done: bool | None = None) -> list[Task]:
    tasks = select(Task)
    if done is not None:
        tasks = tasks.where(Task.done == done)
    if title is not None:
        tasks = tasks.where(col(Task.title).ilike(f"%{title}%"))

    return session.exec(tasks.offset(skip).limit(limit)).all()

def create_task(session: Session, data) -> Task:
    task = Task.model_validate(data)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

def replace_task(session: Session, task_id: int, data) -> Task:
    task = get_task_by_id(session, task_id)
    task.title = data.title
    task.description = data.description
    task.priority = data.priority
    session.commit()
    session.refresh(task)
    return task

def delete_task(session: Session, task_id: int) -> None:
    task = get_task_by_id(session, task_id)
    session.delete(task)
    session.commit()

def patch_task(session: Session, task_id: int, data) -> Task:
    task = get_task_by_id(session, task_id)
    for key, val in data.items():
        setattr(task, key, val)
    session.commit()
    session.refresh(task)
    return task