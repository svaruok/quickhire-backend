from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Worker
from app.schemas import WorkerCreate

router = APIRouter()

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Register Worker
@router.post("/worker/register")
def register_worker(worker: WorkerCreate, db: Session = Depends(get_db)):

    new_worker = Worker(
        name=worker.name,
        phone=worker.phone,
        skill=worker.skill,
        location=worker.location
    )

    db.add(new_worker)
    db.commit()
    db.refresh(new_worker)

    return {
        "message": "Worker registered successfully",
        "worker_id": new_worker.id
    }

# Get Workers
@router.get("/workers")
def get_workers(db: Session = Depends(get_db)):

    workers = db.query(Worker).all()

    return workers