from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def create_user(db: Session, user_data: schemas.UserCreate) -> models.User:
    user = models.User(name=user_data.name, email=str(user_data.email))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_users(db: Session, limit: int, offset: int) -> list[models.User]:
    return list(db.scalars(select(models.User).offset(offset).limit(limit)).all())


def get_user(db: Session, user_id: int) -> models.User | None:
    return db.get(models.User, user_id)


def create_task(db: Session, task_data: schemas.TaskCreate) -> models.Task:
    task = models.Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks(
    db: Session,
    limit: int,
    offset: int,
    status: models.TaskStatus | None = None,
    user_id: int | None = None,
) -> list[models.Task]:
    query = select(models.Task)
    if status is not None:
        query = query.where(models.Task.status == status)
    if user_id is not None:
        query = query.where(models.Task.user_id == user_id)
    return list(db.scalars(query.offset(offset).limit(limit)).all())


def get_task(db: Session, task_id: int) -> models.Task | None:
    return db.get(models.Task, task_id)


def update_task(
    db: Session, task: models.Task, task_data: schemas.TaskUpdate
) -> models.Task:
    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()
