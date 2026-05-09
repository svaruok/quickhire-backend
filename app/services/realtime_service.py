import json

from app.redis_client import redis_client

def publish_job_event(
    worker_id,
    job_data
):

    redis_client.publish(
        f"worker_channel:{worker_id}",
        json.dumps(job_data)
    )
def publish_location_update(
    worker_id,
    latitude,
    longitude
):

    redis_client.publish(
        f"tracking:{worker_id}",
        json.dumps({
            "type": "LOCATION_UPDATE",
            "worker_id": worker_id,
            "latitude": latitude,
            "longitude": longitude
        })
    )
def publish_job_accepted(
    recruiter_id,
    job_id,
    worker_id
):

    redis_client.publish(
        f"recruiter:{recruiter_id}",
        json.dumps({
            "type": "JOB_ACCEPTED",
            "job_id": job_id,
            "worker_id": worker_id
        })
    )