from geopy.distance import geodesic

def calculate_worker_score(
    worker,
    job
):

    worker_coords = (
        worker.latitude,
        worker.longitude
    )

    job_coords = (
        job.latitude,
        job.longitude
    )

    distance_km = geodesic(
        worker_coords,
        job_coords
    ).km

    score = (
        (worker.rating * 40)
        +
        (worker.experience * 10)
        -
        (distance_km * 5)
    )

    return score

def find_nearby_workers(
    job,
    workers,
    seconds_waited=0
):
    seconds_waited=0
    radius_km = get_dispatch_radius(
    seconds_waited
)

    matched_workers = []

    for worker in workers:

        score = calculate_worker_score(
            worker,
            job
        )

        matched_workers.append({
            "worker_id": worker.id,
            "name": worker.name,
            "rating": worker.rating,
            "experience": worker.experience,
            "score": round(score, 2)
        })

    # Sort highest score first
    matched_workers.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return matched_workers
def get_dispatch_radius(
    seconds_waited
):

    if seconds_waited < 30:
        return 3

    elif seconds_waited < 60:
        return 5

    elif seconds_waited < 90:
        return 10

    return 20