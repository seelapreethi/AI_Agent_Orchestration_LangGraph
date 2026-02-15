from app.celery_app import celery_app
from app.agents.workflow import build_graph
from app.core.database import SessionLocal
from app.core.crud import update_task
from app.core.logger import logger


@celery_app.task(bind=True, name="agent.run_workflow")
def run_agent_workflow(self, task_id: str, user_input: str):
    """
    Executes the multi-agent LangGraph workflow asynchronously.
    Updates task state in PostgreSQL.
    """

    db = SessionLocal()

    try:
        logger.info(f"[Task {task_id}] Workflow started.")

        # Update status → RUNNING
        update_task(db, task_id, status="RUNNING")

        # Build LangGraph workflow
        graph = build_graph()

        # Execute graph
        result = graph.invoke({
            "input": user_input,
            "research": None,
            "draft": None,
            "review": None,
            "final_output": None
        })

        final_output = result.get("final_output", "No output generated.")

        # Update status → WAITING_APPROVAL
        update_task(
            db,
            task_id,
            status="WAITING_APPROVAL",
            result=final_output
        )

        logger.info(f"[Task {task_id}] Workflow completed. Waiting for approval.")

        return final_output

    except Exception as e:
        logger.error(f"[Task {task_id}] Workflow failed: {str(e)}")

        update_task(
            db,
            task_id,
            status="FAILED",
            result=str(e)
        )

        raise e

    finally:
        db.close()
