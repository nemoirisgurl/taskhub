from fastapi import HTTPException, status
from sqlmodel import Session, col, select
from app.models import Task

def get_task_by_id(session: Session, task_id: int, user_id: int) -> Task:
    task = session.get(Task, task_id)
    if task is None or task.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task

def list_tasks(session: Session, user_id: int, skip: int = 0, limit: int = 20, title: str | None = None, done: bool | None = None, ) -> list[Task]:
    tasks = select(Task)
    if done is not None:
        tasks = tasks.where(Task.done == done)
    if title is not None:
        tasks = tasks.where(col(Task.title).ilike(f"%{title}%"))
    if user_id is not None:
        tasks = tasks.where(Task.user_id == user_id)

    return session.exec(tasks.offset(skip).limit(limit)).all()

def create_task(session: Session, data, user_id: int) -> Task:
    task = Task.model_validate(data)
    task.user_id = user_id
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

def replace_task(session: Session, task_id: int, data, user_id: int) -> Task:
    task = get_task_by_id(session, task_id, user_id)
    task.sqlmodel_update(data.model_dump())
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

def delete_task(session: Session, task_id: int, user_id: int) -> None:
    task = get_task_by_id(session, task_id, user_id)
    session.delete(task)
    session.commit()

def patch_task(session: Session, task_id: int, data, user_id: int) -> Task:
    task = get_task_by_id(session, task_id, user_id)
    task.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(task)
    session.commit()
    session.refresh(task)
    return task