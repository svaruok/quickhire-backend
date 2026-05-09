from celery import Celery

celery = Celery(
    "quickhire",
    broker="redis://localhost:6379/0"
)