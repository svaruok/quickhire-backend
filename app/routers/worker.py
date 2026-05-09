from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import WorkerCreate, LoginRequest
from app.redis_client import redis_client
from app.auth.auth_handler import (
    create_access_token,
    hash_password,
    verify_password
)
from app.database import SessionLocal
from app.models import Worker
from geoalchemy2.elements import WKTElement
from app.services.realtime_service import (
    publish_location_update
)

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
        location=worker.location,

        latitude=worker.latitude,
        longitude=worker.longitude,
        location_point=WKTElement(
    f"POINT({worker.longitude} {worker.latitude})",
    srid=4326
),
        password=hash_password(worker.password),
        
    )

    db.add(new_worker)
    db.commit()
    db.refresh(new_worker)

    return {
        "message": "Worker registered successfully",
        "worker_id": new_worker.id
    }
#login worker
@router.post("/worker/login")
def login_worker(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):

    worker = db.query(Worker).filter(
        Worker.phone == login_data.phone
    ).first()

    if not worker:
        return {"error": "Worker not found"}

    if not verify_password(
    login_data.password,
    worker.password
):
        return {"error": "Invalid password"}

    token = create_access_token({
        "worker_id": worker.id,
        "role": "worker"
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
# Get Workers
@router.get("/workers")
def get_workers(db: Session = Depends(get_db)):

    workers = db.query(Worker).all()

    return workers
@router.put("/worker/status")
def update_worker_status(
    worker_id: int,
    status: str,
    db: Session = Depends(get_db)
):

    worker = db.query(Worker).filter(
        Worker.id == worker_id
    ).first()

    if not worker:
        return {"error": "Worker not found"}

    # Update PostgreSQL
    worker.status = status

    db.commit()

    # Update Redis
    redis_client.set(
        f"worker:{worker.id}:status",
        status
    )

    return {
        "message": "Status updated",
        "status": worker.status
    }
@router.put("/worker/location")
def update_worker_location(
    worker_id: int,
    latitude: float,
    longitude: float,
    db: Session = Depends(get_db)
):
    

    worker = db.query(Worker).filter(
        Worker.id == worker_id
    ).first()

    if not worker:
        return {"error": "Worker not found"}

    worker.latitude = latitude
    worker.longitude = longitude
    redis_client.geoadd(
    "workers_geo",
    [longitude, latitude, worker.id]
)
    db.commit()
    publish_location_update(
    worker.id,
    latitude,
    longitude
)

    return {
        "message": "Location updated"
    }
@router.get("/redis-test")
def redis_test():

    redis_client.set(
        "quickhire",
        "working"
    )

    value = redis_client.get(
        "quickhire"
    )

    return {
        "redis": value
    }
@router.post("/worker/heartbeat")
def worker_heartbeat(
    worker_id: int
):

    redis_client.setex(
        f"worker:{worker_id}:heartbeat",
        15,
        "alive"
    )

    return {
        "message": "heartbeat received"
    }