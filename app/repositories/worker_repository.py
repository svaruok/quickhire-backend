from app.models import Worker
from sqlalchemy import text

class WorkerRepository:

    @staticmethod
    def get_available_workers(db):

        return db.query(Worker).filter(
            Worker.status == "ONLINE"
        ).all()

    @staticmethod
    def get_worker_by_id(
        db,
        worker_id
    ):

        return db.query(Worker).filter(
            Worker.id == worker_id
        ).first()

    @staticmethod
    def get_nearby_workers_postgis(
        db,
        longitude,
        latitude,
        radius_km
    ):

        query = text("""

            SELECT *
            FROM workers

            WHERE status = 'ONLINE'

            AND ST_DWithin(
                location_point,
                ST_GeographyFromText(
                    'SRID=4326;POINT(:longitude :latitude)'
                ),
                :radius_meters
            )

        """)

        result = db.execute(
            query,
            {
                "longitude": longitude,
                "latitude": latitude,
                "radius_meters": radius_km * 1000
            }
        )

        return result.fetchall()