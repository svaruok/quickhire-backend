from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.tasks import redispatch_job
from app.auth.auth_bearer import JWTBearer
from app.database import SessionLocal
from app.models import Job, Worker
from app.schemas import JobCreate

from app.services.matching_service import find_nearby_workers
from app.services.notification_service import (
    process_job_notifications
)

from app.repositories.worker_repository import WorkerRepository
from app.repositories.job_repository import JobRepository
from fastapi import BackgroundTasks
router = APIRouter()
from geoalchemy2.elements import WKTElement
# Database Dependency
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# Create Job
@router.post(
    "/jobs/create",
    dependencies=[Depends(JWTBearer(["recruiter"]))]
)
def create_job(
    job: JobCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    # Prepare job data
    job_data = job.dict()

    job_data["location_point"] = WKTElement(
        f"POINT({job.longitude} {job.latitude})",
        srid=4326
    )

    # Create Job
    new_job = JobRepository.create_job(
        db,
        job_data
    )
    redispatch_job.apply_async(
    args=[new_job.id, 30],
    countdown=30
)
    new_job.status = "DISPATCHING"
    db.commit()


    # Match nearby workers
    workers = WorkerRepository.get_available_workers(db)
    matched_workers = find_nearby_workers(
        new_job,
        workers,
        0
    )

    # Background notification task
    background_tasks.add_task(
        process_job_notifications,
        matched_workers,
        db,
        new_job
    )
    new_job.status = "WAITING_WORKER"
    db.commit()

    return {
        "message": "Job created successfully",
        "job_id": new_job.id
    }

# Get Jobs
@router.get("/jobs")
def get_jobs(
    db: Session = Depends(get_db)
):

    jobs = JobRepository.get_all_jobs(db)

    return jobs

# Nearby Workers
@router.get("/jobs/{job_id}/nearby-workers")
def get_nearby_workers(
    job_id: int,
    db: Session = Depends(get_db)
):

    # Find Job

    job = JobRepository.get_job_by_id(
    db,
    job_id
)

    if not job:
        return {"error": "Job not found"}

    # Find available workers
    workers = WorkerRepository.get_available_workers(db)

    # Match workers
    matched_workers = find_nearby_workers(
    job,
    workers,
    0
)
    return matched_workers