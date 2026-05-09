from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from geopy.distance import geodesic
from app.database import SessionLocal
from app.models import Application, Worker, Job
from app.schemas import ApplyJob
from app.auth.auth_bearer import JWTBearer
from app.services.location_service import (
    calculate_eta
)
from app.services.realtime_service import (
    publish_job_accepted
)
router = APIRouter()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Apply Job
@router.post(
    "/jobs/apply",
    dependencies=[Depends(JWTBearer(["worker"]))]
)
def apply_job(application: ApplyJob, db: Session = Depends(get_db)):

    new_application = Application(
        worker_id=application.worker_id,
        job_id=application.job_id
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return {
        "message": "Applied successfully",
        "application_id": new_application.id
    }

# Get Applicants
@router.get("/jobs/{job_id}/applicants")
def get_applicants(job_id: int, db: Session = Depends(get_db)):

    applications = db.query(Application).filter(
        Application.job_id == job_id
    ).all()

    return applications
@router.post("/jobs/{job_id}/accept")
def accept_job(
    job_id: int,
    worker_id: int,
    db: Session = Depends(get_db)
):

    # LOCK the job row
    job = db.query(Job).filter(
        Job.id == job_id
    ).with_for_update().first()

    # Job not found
    if not job:
        return {"error": "Job not found"}

    # Already assigned
    if job.status != "OPEN":

        return {
            "error": "Job already assigned"
        }

    # Assign worker
    job.status = "ASSIGNED"

    job.assigned_worker_id = worker_id

    # Make worker busy
    worker = db.query(Worker).filter(
        Worker.id == worker_id
    ).first()

    if worker:
        worker.status = "BUSY"

    db.commit()
    from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from geopy.distance import geodesic
from app.database import SessionLocal
from app.models import Application, Worker, Job
from app.schemas import ApplyJob
from app.auth.auth_bearer import JWTBearer
from app.services.realtime_service import (
    publish_job_accepted
)
router = APIRouter()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Apply Job
@router.post(
    "/jobs/apply",
    dependencies=[Depends(JWTBearer(["worker"]))]
)
def apply_job(application: ApplyJob, db: Session = Depends(get_db)):

    new_application = Application(
        worker_id=application.worker_id,
        job_id=application.job_id
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return {
        "message": "Applied successfully",
        "application_id": new_application.id
    }

# Get Applicants
@router.get("/jobs/{job_id}/applicants")
def get_applicants(job_id: int, db: Session = Depends(get_db)):

    applications = db.query(Application).filter(
        Application.job_id == job_id
    ).all()

    return applications
@router.post("/jobs/{job_id}/accept")
def accept_job(
    job_id: int,
    worker_id: int,
    db: Session = Depends(get_db)
):

    # LOCK the job row
    job = db.query(Job).filter(
        Job.id == job_id
    ).with_for_update().first()

    # Job not found
    if not job:
        return {"error": "Job not found"}

    # Already assigned
    if job.status != "WAITING_WORKER":

        return {
            "error": "Job already assigned"
        }

    # Assign worker
    job.status = "ASSIGNED"

    job.assigned_worker_id = worker_id

    # Make worker busy
    worker = db.query(Worker).filter(
        Worker.id == worker_id
    ).first()

    if worker:
        worker.status = "BUSY"
        worker.accepted_jobs += 1

    db.commit()
    publish_job_accepted(
    1,
    job.id,
    worker.id
)
    return {
    "message": "Job accepted successfully"
}
@router.post("/jobs/{job_id}/complete")
def complete_job(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {"error": "Job not found"}

    worker = db.query(Worker).filter(
        Worker.id == job.assigned_worker_id
    ).first()

    if worker:

        worker.completed_jobs += 1

        worker.status = "ONLINE"

    job.status = "COMPLETED"

    db.commit()

    return {
        "message": "Job completed"
    }
@router.post("/jobs/{job_id}/cancel")
def cancel_job(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {"error": "Job not found"}

    worker = db.query(Worker).filter(
        Worker.id == job.assigned_worker_id
    ).first()

    if worker:

        worker.cancelled_jobs += 1

        worker.status = "ONLINE"

    job.status = "CANCELLED"

    db.commit()

    return {
        "message": "Job cancelled"
    }
@router.get("/jobs/{job_id}/eta")
def get_worker_eta(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        return {"error": "Job not found"}

    worker = db.query(Worker).filter(
        Worker.id == job.assigned_worker_id
    ).first()

    if not worker:
        return {"error": "Worker not assigned"}

    eta = calculate_eta(
        worker.latitude,
        worker.longitude,
        job.latitude,
        job.longitude
    )

    return eta