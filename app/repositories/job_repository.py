from app.models import Job

class JobRepository:

    @staticmethod
    def create_job(db, job_data):

        new_job = Job(**job_data)

        db.add(new_job)

        db.commit()

        db.refresh(new_job)

        return new_job

    @staticmethod
    def get_all_jobs(db):

        return db.query(Job).all()

    @staticmethod
    def get_job_by_id(
        db,
        job_id
    ):

        return db.query(Job).filter(
            Job.id == job_id
        ).first()