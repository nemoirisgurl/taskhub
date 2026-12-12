from fastapi import APIRouter, Depends, HTTPException, Query, status
from app.deps import pagination, verify_api_key, rate_limit
from app.schema import TaskRead
import app.services.task_service as task_service
from app.schema import TaskCreate, TaskUpdate, Task

router = APIRouter(prefix="/tasks", tags=["tasks"], dependencies=[Depends(rate_limit), Depends(verify_api_key)])

@router.get("", response_model=list[TaskRead])
def list_tasks(page: dict = Depends(pagination)):
    return task_service.list_tasks(**page)


@router.post("/tasks", response_model=Task, status_code=201, tags=["tasks"], summary="Create a new task", responses={409: {"description": "Task with this title already exists"}})
def create_task(task_create: TaskCreate):
    new_task = Task(id=task_service.next_id, **task_create.model_dump())
    for task in task_service.tasks:
        if task.title == new_task.title and task.done is False:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Task with this title already exists")
    task_service.tasks.append(new_task)
    task_service.next_id += 1
    return new_task

@router.get("/tasks", response_model=list[Task], tags=["tasks"], summary="Get all tasks with title, done and limit", responses={404: {"description": "No tasks found"}})
def get_tasks(done: bool | None = None, limit: int | None = Query(default=None), title: str | None = Query(default=None)):
    filtered_tasks = task_service.tasks
    if title is not None:
        filtered_tasks = [task for task in filtered_tasks if title.lower() in task.title.lower()]
    if done is not None:
        filtered_tasks = [task for task in filtered_tasks if task.done == done]
    if limit is not None:
        filtered_tasks = filtered_tasks[:limit]
    return filtered_tasks


@router.get("/tasks/{task_id}", response_model=TaskRead, tags=["tasks"], summary="Get a task by ID", responses={404: {"description": "Task not found"}})
def get_task(task_id: int):
    task = task_service.get_task_by_id(task_id)
    return task

@router.put("/tasks/{task_id}", response_model=Task, tags=["tasks"], summary="Update a task by ID", responses={404: {"description": "Task not found"}})
def update_task(task_id: int, task_update: TaskCreate):
    task = task_service.get_task_by_id(task_id)
    task.title = task_update.title
    task.description = task_update.description
    task.priority = task_update.priority
    return task

@router.delete("/tasks/{task_id}", status_code=204, tags=["tasks"], summary="Delete a task by ID", responses={404: {"description": "Task not found"}})
def delete_task(task_id: int):
    task = task_service.get_task_by_id(task_id)
    task_service.tasks.remove(task)
    return {"message": "Task deleted"}

@router.patch("/tasks/{task_id}", response_model=Task, tags=["tasks"], summary="Partially update a task by ID", responses={404: {"description": "Task not found"}})
def patch_task(task_id: int, task_update: TaskUpdate):
    task = task_service.get_task_by_id(task_id)
    updated_task = task_update.model_dump(exclude_unset=True)
    for key, val in updated_task.items():
        setattr(task, key, val)
    return task