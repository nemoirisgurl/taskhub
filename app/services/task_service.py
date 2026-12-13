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

def list_tasks(skip: int = 0, limit: int = 20, title: str | None = None, done: bool | None = None) -> list[Task]:
    filtered_tasks = tasks
    if title is not None:
        filtered_tasks = [task for task in filtered_tasks if title.lower() in task.title.lower()]
    if done is not None:
        filtered_tasks = [task for task in filtered_tasks if task.done == done]
    return filtered_tasks[skip: skip + limit]

def create_task(task_create: TaskCreate) -> Task:
    global next_id
    new_task = Task(id=next_id, **task_create.model_dump())
    for task in tasks:
        if task.title == new_task.title and task.done is False:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Task with this title already exists")
    tasks.append(new_task)
    next_id += 1
    return new_task

def replace_task(task_id: int, task_update: TaskCreate) -> Task:
    task = get_task_by_id(task_id)
    task.title = task_update.title
    task.description = task_update.description
    task.priority = task_update.priority
    return task

def delete_task(task_id: int) -> None:
    task = get_task_by_id(task_id)
    tasks.remove(task)
    
def patch_task(task_id: int, task_update: TaskUpdate) -> Task:
    task = get_task_by_id(task_id)
    updated_task = task_update.model_dump(exclude_unset=True)
    for key, val in updated_task.items():
        setattr(task, key, val)
    return task