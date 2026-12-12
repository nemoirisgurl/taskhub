from fastapi import HTTPException, status
from app.schema import Task, TaskCreate, TaskUpdate

tasks: list[Task] = []
next_id = 0

def get_task_by_id(task_id: int) -> Task | None:
    if not tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

def list_tasks(skip: int = 0, limit: int = 20) -> list[Task]:
    return tasks[skip: skip + limit]