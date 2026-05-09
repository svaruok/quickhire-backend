from app.celery_worker import celery
from app.database import SessionLocal
from app.models import Job, Worker

from app.services.matching_service import (
    find_nearby_workers
)

@celery.task
def redispatch_job(
    job_id,
    seconds_waited
):

    db = SessionLocal()

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return

    # Already assigned
    if job.status != "WAITING_WORKER":
        return

    workers = db.query(Worker).filter(
        Worker.status == "ONLINE"
    ).all()

    matched_workers = find_nearby_workers(
        job,
        workers,
        seconds_waited
    )

    print(
        f"Redispatching job {job_id}"
    )

    print(matched_workers)
@celery.task
def test_task():

    print("Celery working 🔥")
from app.firebase.send_notification import (
    send_push_notification
)

@celery.task
def send_notification_task(
    token,
    title,
    body
):

    send_push_notification(
        token,
        title,
        body
    )

    print("Notification sent")