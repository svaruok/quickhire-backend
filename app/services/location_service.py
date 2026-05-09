from geopy.distance import geodesic

def calculate_eta(
    worker_lat,
    worker_lon,
    job_lat,
    job_lon
):

    worker_coords = (
        worker_lat,
        worker_lon
    )

    job_coords = (
        job_lat,
        job_lon
    )

    distance_km = geodesic(
        worker_coords,
        job_coords
    ).km

    # Assume average speed = 30 km/h
    eta_minutes = (
        distance_km / 30
    ) * 60

    return {
        "distance_km": round(distance_km, 2),
        "eta_minutes": round(eta_minutes, 2)
    }