from fastapi import HTTPException, status, Query
from sqlmodel import Session, col, select
from sqlalchemy import func
from app.models import Task
from app.schema import TaskPage

SORTABLE_COLUMNS = {
    "priority": Task.priority,
    "title": Task.title,
    "created_at": Task.created_at,
}

def get_task_by_id(session: Session, task_id: int, user_id: int) -> Task:
    task = session.get(Task, task_id)
    if task is None or task.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task

def list_tasks(
    session: Session,
    user_id: int,
    page: int = 1,
    size: int = 10,
    q: str | None = None,
    done: bool | None = None,
    priority: int | None = None,
    sort: str | None = None
):
    conditions = [Task.user_id == user_id]

    order_by = []
    if q:
        conditions.append(col(Task.title).ilike(f"%{q}%"))
    if done is not None:
        conditions.append(Task.done == done)
    if priority is not None:
        conditions.append(Task.priority == priority)

    if sort:
        descending = sort.startswith("-")
        column = SORTABLE_COLUMNS[sort.lstrip("-")]
        order_by.append(column.desc() if descending else column.asc())
    order_by.append(Task.id)

    total = session.exec(
        select(func.count()).select_from(Task).where(*conditions)
    ).one()

    items = session.exec(
        select(Task)
        .where(*conditions)
        .order_by(*order_by)
        .offset((page - 1) * size)
        .limit(size)
    ).all()

    return {"items": items, "total": total, "page": page, "size": size}

def create_task(session: Session, data, user_id: int) -> Task:
    existing = session.exec(
        select(Task).where(Task.user_id == user_id, Task.title == data.title)
    ).first()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Task with this title already exists",
        )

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
