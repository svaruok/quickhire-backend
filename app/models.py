from sqlalchemy import Column, Integer, String
from app.database import Base

# Worker Table
class Worker(Base):
    __tablename__ = "workers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone = Column(String, unique=True, nullable=False)
    skill = Column(String, nullable=False)
    location = Column(String, nullable=False)

# Job Table
class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    location = Column(String, nullable=False)
    wage = Column(String, nullable=False)

# Application Table
class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    worker_id = Column(Integer, nullable=False)
    job_id = Column(Integer, nullable=False)