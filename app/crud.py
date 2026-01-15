from sqlalchemy.orm import Session
from . import models, schemas

def create_task(db: Session, data: schemas.TaskCreate) -> models.Task:
    task = models.Task(title=data.title, done=False)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task(db: Session, task_id: int) -> models.Task | None:
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def list_tasks(db: Session, limit: int = 50, offset: int = 0) -> list[models.Task]:
    return db.query(models.Task).order_by(models.Task.id.desc()).offset(offset).limit(limit).all()

def update_task(db: Session, task: models.Task, data: schemas.TaskUpdate) -> models.Task:
    if data.title is not None:
        task.title = data.title
    if data.done is not None:
        task.done = data.done
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()
