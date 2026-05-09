import asyncio
from app.services.realtime_service import (
    publish_job_event
)

from app.firebase.send_notification import send_push_notification
from app.repositories.worker_repository import WorkerRepository
from app.tasks import (
    send_notification_task
)
def process_job_notifications(
    matched_workers,
    db,
    job
):

    for matched in matched_workers:

        worker = WorkerRepository.get_worker_by_id(
            db,
            matched["worker_id"]
        )

        if worker:

            notify_worker_about_job(
                worker,
                job
            )
            publish_job_event(
    worker.id,
    {
        "type": "NEW_JOB",
        "job_id": job.id,
        "title": job.title,
        "location": job.location,
        "wage": job.wage
    }
)
def notify_worker_about_job(worker, job):

    # Skip if no FCM token
    if not worker.fcm_token:
        return

    title = "New Job Nearby"

    body = (
        f"{job.title} • "
        f"{job.wage}"
    )

    print("Notification service called")

    send_notification_task.delay(
    worker.fcm_token,
    title,
    body
)