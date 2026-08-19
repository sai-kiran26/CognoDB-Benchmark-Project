from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


from app import crud, models, schemas
from app.database import get_db

app = FastAPI(title="Task Manager API", version="1.0.0")


def not_found(resource: str) -> HTTPException:
    return HTTPException(status_code=404, detail=f"{resource} not found")


@app.get("/")
def root():
    return {"message": "Task Manager API is running", "docs": "/docs"}


@app.post("/users", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_user(db, user_data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="A user with this email already exists")


@app.get("/users", response_model=list[schemas.UserRead])
def list_users(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return crud.get_users(db, limit, offset)


@app.get("/users/{user_id}", response_model=schemas.UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if user is None:
        raise not_found("User")
    return user


@app.post("/tasks", response_model=schemas.TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(task_data: schemas.TaskCreate, db: Session = Depends(get_db)):
    if crud.get_user(db, task_data.user_id) is None:
        raise not_found("User")
    return crud.create_task(db, task_data)


@app.get("/tasks", response_model=list[schemas.TaskRead])
def list_tasks(
    status_filter: models.TaskStatus | None = Query(default=None, alias="status"),
    user_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return crud.get_tasks(db, limit, offset, status_filter, user_id)


@app.get("/tasks/{task_id}", response_model=schemas.TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise not_found("Task")
    return task


@app.put("/tasks/{task_id}", response_model=schemas.TaskRead)
def update_task(
    task_id: int, task_data: schemas.TaskUpdate, db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id)
    if task is None:
        raise not_found("Task")
    if task_data.user_id is not None and crud.get_user(db, task_data.user_id) is None:
        raise not_found("User")
    return crud.update_task(db, task, task_data)


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise not_found("Task")
    crud.delete_task(db, task)
