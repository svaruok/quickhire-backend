from fastapi import FastAPI
import asyncio
from app.routers import media
from app.database import engine, Base
from app.routers import chat
from app.routers import (
    worker,
    jobs,
    applications,
    recruiter
)

from app.websockets.worker_socket import (
    router as ws_router
)

from app.subscribers.job_subscriber import (
    listen_for_jobs
)

from app.monitor.worker_monitor import (
    monitor_worker_presence
)

import app.firebase.firebase_config

from app.firebase.send_notification import (
    send_push_notification
)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include Routers
app.include_router(worker.router)
app.include_router(jobs.router)
app.include_router(applications.router)
app.include_router(recruiter.router)
app.include_router(ws_router)
app.include_router(media.router)
app.include_router(chat.router)
# Home Route
@app.get("/")
def home():

    return {
        "message": "QuickHire Backend Running"
    }

# Test Notification
@app.get("/test-notification")
def test_notification():

    response = send_push_notification(
        token="YOUR_FCM_TOKEN",
        title="QuickHire Test",
        body="Firebase is working 🔥"
    )

    return {
        "response": response
    }

# Startup Tasks
@app.on_event("startup")
async def startup_event():

    asyncio.create_task(
        listen_for_jobs()
    )

    asyncio.create_task(
        monitor_worker_presence()
    )