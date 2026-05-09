import datetime
from datetime import datetime

from sqlalchemy import (
    DateTime
)
from sqlalchemy import Column, Integer, String, Float
from app.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from geoalchemy2 import Geography
# Worker Table
class Worker(Base):
    __tablename__ = "workers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    phone = Column(String, unique=True, nullable=False)

    skill = Column(String, nullable=False)
    location = Column(String, nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    rating = Column(Float, default=5.0)
    experience = Column(Integer, default=0)
    location_point = Column(
    Geography(geometry_type="POINT"),
    nullable=True
)
    completed_jobs = Column(
        Integer,
        default=0
    )

    cancelled_jobs = Column(
        Integer,
        default=0
    )

    accepted_jobs = Column(
        Integer,
        default=0
    )
    
    rejected_jobs = Column(
        Integer,
        default=0
    )
    status = Column(
    String,
    default="CREATED"
)

    password = Column(String, nullable=False)

    fcm_token = Column(String, nullable=True)
    applications = relationship(
    "Application",
    back_populates="worker"
)

# Job Table
class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    description = Column(String, nullable=False)

    location = Column(String, nullable=False)
    wage = Column(String, nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    location_point = Column(
    Geography(geometry_type="POINT"),
    nullable=True
)
    status = Column(
    String,
    default="OPEN"
)
    assigned_worker_id = Column(
    Integer,
    nullable=True
)
    applications = relationship(
    "Application",
    back_populates="job"
)

# Application Table
class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    worker_id = Column(
        Integer,
        ForeignKey("workers.id")
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id")
    )

    worker = relationship(
        "Worker",
        back_populates="applications"
    )

    job = relationship(
        "Job",
        back_populates="applications"
    )
class Recruiter(Base):
    __tablename__ = "recruiters"

    id = Column(Integer, primary_key=True, index=True)

    company_name = Column(String, nullable=False)

    phone = Column(String, unique=True, nullable=False)

    password = Column(String, nullable=False)

    fcm_token = Column(String, nullable=True)
class Message(Base):

    __tablename__ = "messages"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id")
    )

    sender_id = Column(Integer)

    receiver_id = Column(Integer)

    message = Column(String)

    media_url = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
    expires_at = Column(DateTime)