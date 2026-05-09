from pydantic import BaseModel

# Worker Schema
class WorkerCreate(BaseModel):
    name: str
    phone: str
    skill: str
    location: str
    latitude: float
    longitude: float
    password: str
    fcm_token: str | None = None

# Job Schema
class JobCreate(BaseModel):
    title: str
    description: str
    location: str
    wage: str
    latitude: float
    longitude: float
    
class ApplyJob(BaseModel):
    worker_id: int
    job_id: int

class RecruiterCreate(BaseModel):
    company_name: str
    phone: str
    password: str
    fcm_token: str | None = None
class LoginRequest(BaseModel):
    phone: str
    password: str