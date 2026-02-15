import uuid
from sqlalchemy.orm import Session
from app.core.models import Task

def create_task(db: Session):
    task_id = str(uuid.uuid4())

    db_task = Task(
        id=task_id,
        status="PENDING",
        result=None,
        approved=False
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

def get_task(db: Session, task_id: str):
    return db.query(Task).filter(Task.id == task_id).first()

def update_task(db: Session, task_id: str, **kwargs):
    task = get_task(db, task_id)
    if not task:
        return None

    for key, value in kwargs.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task
