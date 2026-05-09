from fastapi import APIRouter, WebSocket
from app.auth.auth_handler import verify_token
router = APIRouter()

connected_workers = {}
tracking_connections = {}
recruiter_connections = {}
async def send_job_to_worker(
    worker_id,
    job_data
):

    websocket = connected_workers.get(worker_id)

    if websocket:

        await websocket.send_json(job_data)
@router.websocket("/ws/{worker_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    worker_id: int,
    token: str
):

    payload = verify_token(token)

    if not payload:

        await websocket.close()

        return

    if payload.get("role") != "worker":

        await websocket.close()

        return

    await websocket.accept()

    connected_workers[worker_id] = websocket

    try:

        while True:

            data = await websocket.receive_text()

            await websocket.send_text(
                f"Message received: {data}"
            )

    except:

        connected_workers.pop(
            worker_id,
            None
        )
@router.websocket("/tracking/{worker_id}")
async def tracking_socket(
    websocket: WebSocket,
    worker_id: int
):

    await websocket.accept()

    tracking_connections.setdefault(
        worker_id,
        []
    ).append(websocket)

    try:

        while True:

            await websocket.receive_text()

    except:

        tracking_connections[
            worker_id
        ].remove(websocket)
@router.websocket("/recruiter/ws/{recruiter_id}")
async def recruiter_socket(
    websocket: WebSocket,
    recruiter_id: int,
    token: str
):
    payload = verify_token(token)
    if not payload:
        await websocket.close()
        return
    if payload.get("role") != "recruiter":
        await websocket.close()
        return
    await websocket.accept()

    recruiter_connections[
        recruiter_id
    ] = websocket

    try:

        while True:

            await websocket.receive_text()

    except:

        recruiter_connections.pop(
            recruiter_id,
            None
        )