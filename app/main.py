from fastapi import FastAPI

from app.database import engine, Base
from app.routers import worker, jobs, applications

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include Routers
app.include_router(worker.router)
app.include_router(jobs.router)
app.include_router(applications.router)

# Home Route
@app.get("/")
def home():
    return {"message": "QuickHire Backend Running"}