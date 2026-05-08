from pydantic import BaseModel

# Worker Schema
class WorkerCreate(BaseModel):
    name: str
    phone: str
    skill: str
    location: str

# Job Schema
class JobCreate(BaseModel):
    title: str
    description: str
    location: str
    wage: str

class ApplyJob(BaseModel):
    worker_id: int
    job_id: int