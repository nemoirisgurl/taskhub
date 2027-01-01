import asyncio
import time
import logging
import re
import uuid

from contextvars import ContextVar
from fastapi import FastAPI, Request, Depends
from datetime import datetime
from app.deps import get_current_user
from app.deps import get_current_user
from app.routers import tasks, health, auth, admin
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlmodel import select

from app.database import get_session
from app.models import User, Task  

templates = Jinja2Templates(directory="templates")
request_id = ContextVar("request_id", default="-")

class RequestIDFilter(logging.Filter):
    def filter(self, record):
        record.request_id = request_id.get()
        return True

handler = logging.StreamHandler()
handler.addFilter(RequestIDFilter())
handler.setFormatter(
    logging.Formatter("%(asctime)s%(levelname)s [%(request_id)s] %(message)s")
    )    
logger = logging.getLogger("app")
logger.addHandler(handler)
logger.setLevel(logging.INFO)

app = FastAPI(title="TaskHub API", version="0.1.0")
app.include_router(tasks.router)
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(admin.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Process-Time"],
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    response.headers["X-Process-Time"] = f"{duration:.6f}"
    return response

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    incoming = request.headers.get("X-Request-ID", "")
    if re.fullmatch(r"[A-Za-z0-9-]{1,64}", incoming):
        new_request_id = incoming
    else:
        new_request_id =str(uuid.uuid4())
        
    token = request_id.set(new_request_id)
    try:
        logger.info("start %s %s", request.method, request.url.path)
        response = await call_next(new_request_id)
        response.headers["X-Request-ID"] = new_request_id
        logger.info("end status=%s", response.status_code)
        return response
    except Exception:
        logger.exception("unhandled error")
        raise
    finally:
        request_id.reset(token)

@app.get("/", response_class=HTMLResponse)
def index(request: Request, user = Depends(get_current_user), session = Depends(get_session)):
    if user is None:
        return
    tasks = session.exec(select(Task)).all()
    return templates.TemplateResponse(request, "index.html", {"user": user, "tasks": tasks})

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
    
@app.get("/slow")
async def slow():
    await asyncio.sleep(1)
    return {"message" : "done"}

@app.get("/slow-sync")
def slow():
    time.sleep(1)
    return {"message" : "done"}
