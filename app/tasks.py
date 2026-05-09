from app.celery_worker import celery
from app.database import SessionLocal
from app.models import Job, Worker
from datetime import datetime

from app.models import Message
from app.supabase_client import supabase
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
@celery.task
def cleanup_expired_media():

    db = SessionLocal()

    expired_messages = db.query(Message).filter(
        Message.expires_at < datetime.utcnow()
    ).all()

    for message in expired_messages:

        if message.media_url:

            try:

                path = (
                    message.media_url
                    .split("chat-media/")[1]
                    .split("?")[0]
                )

                supabase.storage.from_(
                    "quickhire-media"
                ).remove(
                    [f"chat-media/{path}"]
                )

            except Exception as e:

                print(e)

        db.delete(message)

    db.commit()

    print("Expired media cleaned")