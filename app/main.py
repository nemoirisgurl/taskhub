from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="TaskHub API", version="0.1.0")


@app.get("/hello")
def hello():
    return {"message": "Hello, TaskHub!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/about")
def about():
    return {"app": "Taskhub", 
            "version": "0.1", 
            "student": "nemonopi",
            "description": "แสดงข้อมูลเกี่ยวกับ Taskhub และนักศึกษา",
            "tags": ["about", "info", "metadata"]}

@app.get("/time")
def get_time():
    current_time = datetime.now()
    return {"time": current_time.isoformat(),
            "timestamp": current_time.timestamp(),
            "description": "แสดงเวลาปัจจุบันในรูปแบบ ISO 8601 และ timestamp",
            "tags": ["time", "datetime", "isoformat", "timestamp"]}