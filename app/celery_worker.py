from celery import Celery

celery = Celery(
    "quickhire",
    broker="redis://redis:6379/0"
)

celery.conf.beat_schedule = {

    "cleanup-expired-media": {

        "task": "app.tasks.cleanup_expired_media",

        "schedule": 3600.0
    }
}