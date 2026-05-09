from fastapi import (
    APIRouter,
    WebSocket,
    Depends
)
from datetime import (
    datetime,
    timedelta
)
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Message

router = APIRouter()

chat_connections = {}

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

@router.websocket("/ws/chat/{job_id}")

async def chat_socket(
    websocket: WebSocket,
    job_id: int
):

    db = SessionLocal()

    await websocket.accept()

    if job_id not in chat_connections:

        chat_connections[job_id] = []

    chat_connections[job_id].append(
        websocket
    )

    try:

        while True:

            data = await websocket.receive_json()

            # Save message
            new_message = Message(
                job_id=job_id,
                sender_id=data["sender_id"],
                receiver_id=data["receiver_id"],
                message=data.get("message"),
                media_url=data.get("media_url"),
                expires_at=datetime.utcnow() + timedelta(days=1)
            )

            db.add(new_message)

            db.commit()

            db.refresh(new_message)

            response_data = {
                "id": new_message.id,
                "job_id": job_id,
                "sender_id": new_message.sender_id,
                "receiver_id": new_message.receiver_id,
                "message": new_message.message,
                "media_url": new_message.media_url
            }

            for connection in chat_connections[job_id]:

                await connection.send_json(
                    response_data
                )

    except:

        chat_connections[job_id].remove(
            websocket
        )

        db.close()
@router.websocket("/ws/chat/{job_id}")

async def chat_socket(
    websocket: WebSocket,
    job_id: int
):

    db = SessionLocal()

    await websocket.accept()

    if job_id not in chat_connections:

        chat_connections[job_id] = []

    chat_connections[job_id].append(
        websocket
    )

    try:

        while True:

            data = await websocket.receive_json()

            # Save message
            new_message = Message(
                job_id=job_id,
                sender_id=data["sender_id"],
                receiver_id=data["receiver_id"],
                message=data.get("message"),
                media_url=data.get("media_url")
            )

            db.add(new_message)

            db.commit()

            db.refresh(new_message)

            response_data = {
                "id": new_message.id,
                "job_id": job_id,
                "sender_id": new_message.sender_id,
                "receiver_id": new_message.receiver_id,
                "message": new_message.message,
                "media_url": new_message.media_url
            }

            for connection in chat_connections[job_id]:

                await connection.send_json(
                    response_data
                )

    except:

        chat_connections[job_id].remove(
            websocket
        )

        db.close()