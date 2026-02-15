from fastapi import FastAPI, WebSocket, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
import asyncio

from app.core.database import engine, get_db
from app.core.models import Base
from app.core.crud import create_task, get_task, update_task
from app.tasks.agent_workflow import run_agent_workflow
from app.core.logger import logger


# Initialize FastAPI
app = FastAPI(title="Multi-Agent Orchestration API")

# Create database tables on startup
Base.metadata.create_all(bind=engine)


# ----------------------------
# Request Schema
# ----------------------------
class TaskRequest(BaseModel):
    input: str


# ----------------------------
# Health Check
# ----------------------------
@app.get("/")
def health_check():
    return {"status": "API running"}


# ----------------------------
# Start Task
# ----------------------------
@app.post("/tasks")
def start_task(request: TaskRequest, db: Session = Depends(get_db)):
    """
    Creates a new task and dispatches it to Celery worker.
    """

    task = create_task(db)

    logger.info(f"[Task {task.id}] Created. Dispatching to worker.")

    run_agent_workflow.delay(task.id, request.input)

    return {"task_id": task.id}


# ----------------------------
# Get Task Status
# ----------------------------
@app.get("/tasks/{task_id}")
def get_status(task_id: str, db: Session = Depends(get_db)):
    task = get_task(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return {
        "status": task.status,
        "result": task.result,
        "approved": task.approved
    }


# ----------------------------
# Approve Task
# ----------------------------
@app.post("/tasks/{task_id}/approve")
def approve_task(task_id: str, db: Session = Depends(get_db)):
    task = get_task(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    update_task(db, task_id, approved=True, status="COMPLETED")

    logger.info(f"[Task {task_id}] Approved and marked as COMPLETED.")

    return {"message": "Task approved and completed"}


# ----------------------------
# WebSocket Updates
# ----------------------------
@app.websocket("/ws/{task_id}")
async def websocket_updates(websocket: WebSocket, task_id: str):
    await websocket.accept()

    try:
        while True:
            db = next(get_db())
            task = get_task(db, task_id)

            if task:
                await websocket.send_json({
                    "status": task.status,
                    "result": task.result,
                    "approved": task.approved
                })

            await asyncio.sleep(2)

    except Exception as e:
        logger.error(f"[WebSocket {task_id}] Error: {str(e)}")

    finally:
        await websocket.close()
