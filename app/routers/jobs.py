from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Job
from app.schemas import JobCreate

router = APIRouter()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create Job
@router.post("/jobs/create")
def create_job(job: JobCreate, db: Session = Depends(get_db)):

    new_job = Job(
        title=job.title,
        description=job.description,
        location=job.location,
        wage=job.wage
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return {
        "message": "Job created successfully",
        "job_id": new_job.id
    }

# Get Jobs
@router.get("/jobs")
def get_jobs(db: Session = Depends(get_db)):

    jobs = db.query(Job).all()

    return jobs