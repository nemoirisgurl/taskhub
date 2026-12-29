from fastapi import APIRouter, Depends,  Query, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.deps import pagination, require_admin
from app.models import User, Task
from app.schema import UserRead, TaskRead

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])

@router.get("/tasks", response_model=list[TaskRead])
def list_all_tasks(page: dict = Depends(pagination), session: Session = Depends(get_session), user_id: int | None = Query(default=None), done: bool | None = None):
    tasks = select(Task)
    if user_id is not None:
        tasks = tasks.where(Task.user_id == user_id)
    if done is not None:
        tasks = tasks.where(Task.done == done)
    return session.exec(tasks.offset(page["skip"]).limit(page["limit"])).all()

@router.get("/users", response_model=list[UserRead])
def list_all_users(page: dict = Depends(pagination), session: Session = Depends(get_session)):
    users = select(User).offset(page["skip"]).limit(page["limit"])
    return session.exec(users).all()

@router.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int , admin: User = Depends(require_admin), session: Session = Depends(get_session)):
    if admin.id == user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete yourself")
    
    user = session.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    tasks = session.exec(select(Task).where(Task.user_id == user_id)).all()
    for task in tasks:
        session.delete(task)

    session.delete(user)
    session.commit()

