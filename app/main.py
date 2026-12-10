from fastapi import FastAPI, HTTPException, Query
from datetime import datetime
from schema import TaskCreate, Task, TaskUpdate


app = FastAPI(title="TaskHub API", version="0.1.0")

tasks: list[Task] = []
next_id = 0

def get_task_by_id(task_id: int) -> Task | None:
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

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
    
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task_create: TaskCreate):
    global next_id
    task = Task(id=next_id, **task_create.model_dump())
    tasks.append(task)
    next_id += 1
    return task

@app.get("/tasks", response_model=list[Task])
def get_tasks(done: bool | None = None, limit: int | None = Query(default=None), title: str | None = Query(default=None)):
    filtered_tasks = tasks
    if title is not None:
        filtered_tasks = [task for task in filtered_tasks if title.lower() in task.title.lower()]
    if done is not None:
        filtered_tasks = [task for task in filtered_tasks if task.done == done]
    if limit is not None:
        filtered_tasks = filtered_tasks[:limit]
    return filtered_tasks


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = get_task_by_id(task_id)
    return task
    
@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_update: TaskCreate):
    task = get_task_by_id(task_id)
    task.title = task_update.title
    task.description = task_update.description
    task.priority = task_update.priority
    return task

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    task = get_task_by_id(task_id)
    tasks.remove(task)
    return {"message": "Task deleted"}

@app.patch("/tasks/{task_id}", response_model=Task)
def patch_task(task_id: int, task_update: TaskUpdate):
    task = get_task_by_id(task_id)
    updated_task = task_update.model_dump(exclude_unset=True)
    for key, val in updated_task.items():
        setattr(task, key, val)
    return task