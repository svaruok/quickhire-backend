from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Application
from app.schemas import ApplyJob

router = APIRouter()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Apply Job
@router.post("/jobs/apply")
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