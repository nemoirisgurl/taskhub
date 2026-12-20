from fastapi import FastAPI
from datetime import datetime
from app.routers import tasks, health, auth, admin
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="TaskHub API", version="0.1.0")
app.include_router(tasks.router)
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(admin.router)

@app.get("/hello")
def hello():
    return {"message": "Hello, TaskHub!"}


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
    

