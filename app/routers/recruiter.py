from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Recruiter
from app.schemas import RecruiterCreate, LoginRequest
from app.auth.auth_handler import (
    create_access_token,
    hash_password,
    verify_password
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/recruiter/register")
def register_recruiter(
    recruiter: RecruiterCreate,
    db: Session = Depends(get_db)
):

    new_recruiter = Recruiter(
        company_name=recruiter.company_name,
        phone=recruiter.phone,
        password=hash_password(recruiter.password),
        fcm_token=recruiter.fcm_token
    )

    db.add(new_recruiter)
    db.commit()
    db.refresh(new_recruiter)

    return {
        "message": "Recruiter registered",
        "recruiter_id": new_recruiter.id
    }
@router.post("/recruiter/login")
def login_recruiter(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):

    recruiter = db.query(Recruiter).filter(
        Recruiter.phone == login_data.phone
    ).first()

    if not recruiter:
        return {"error": "Recruiter not found"}

    if not verify_password(
    login_data.password,
    recruiter.password
):
        return {"error": "Invalid password"}

    token = create_access_token({
        "recruiter_id": recruiter.id,
        "role": "recruiter"
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }