from fastapi import FastAPI, HTTPException, Query, status
from datetime import datetime


from schema import TaskCreate, Task, TaskUpdate, TaskRead, TaskLockedError


app = FastAPI(title="TaskHub API", version="0.1.0")

tasks: list[Task] = []
next_id = 0

def get_task_by_id(task_id: int) -> Task | None:
    if not tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

@app.get("/hello")
def hello():
    return {"message": "Hello, TaskHub!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/about", tags=["info"], description="Get information about the application")
def about():
    return {"app": "Taskhub", 
            "version": "0.1", 
            "student": "nemonopi",
            }

@app.get("/time")
def get_time():
    current_time = datetime.now()
    return {"time": current_time.isoformat(),
            "timestamp": current_time.timestamp(),
            }
    
@app.post("/tasks", response_model=Task, status_code=201, tags=["tasks"], summary="Create a new task", responses={409: {"description": "Task with this title already exists"}})
def create_task(task_create: TaskCreate):
    global next_id
    new_task = Task(id=next_id, **task_create.model_dump())
    for task in tasks:
        if task.title == new_task.title and task.done is False:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Task with this title already exists")
    tasks.append(new_task)
    next_id += 1
    return new_task

@app.get("/tasks", response_model=list[Task], tags=["tasks"], summary="Get all tasks with title, done and limit", responses={404: {"description": "No tasks found"}})
def get_tasks(done: bool | None = None, limit: int | None = Query(default=None), title: str | None = Query(default=None)):
    filtered_tasks = tasks
    if title is not None:
        filtered_tasks = [task for task in filtered_tasks if title.lower() in task.title.lower()]
    if done is not None:
        filtered_tasks = [task for task in filtered_tasks if task.done == done]
    if limit is not None:
        filtered_tasks = filtered_tasks[:limit]
    return filtered_tasks


@app.get("/tasks/{task_id}", response_model=TaskRead, tags=["tasks"], summary="Get a task by ID", responses={404: {"description": "Task not found"}})
def get_task(task_id: int):
    task = get_task_by_id(task_id)
    return task

@app.put("/tasks/{task_id}", response_model=Task, tags=["tasks"], summary="Update a task by ID", responses={404: {"description": "Task not found"}})
def update_task(task_id: int, task_update: TaskCreate):
    task = get_task_by_id(task_id)
    task.title = task_update.title
    task.description = task_update.description
    task.priority = task_update.priority
    return task

@app.delete("/tasks/{task_id}", status_code=204, tags=["tasks"], summary="Delete a task by ID", responses={404: {"description": "Task not found"}})
def delete_task(task_id: int):
    task = get_task_by_id(task_id)
    tasks.remove(task)
    return {"message": "Task deleted"}

@app.patch("/tasks/{task_id}", response_model=Task, tags=["tasks"], summary="Partially update a task by ID", responses={404: {"description": "Task not found"}})
def patch_task(task_id: int, task_update: TaskUpdate):
    task = get_task_by_id(task_id)
    updated_task = task_update.model_dump(exclude_unset=True)
    for key, val in updated_task.items():
        setattr(task, key, val)
    return task