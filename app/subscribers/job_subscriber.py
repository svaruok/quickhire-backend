import asyncio
import json

from app.pubsub import pubsub

from app.websockets.worker_socket import (
    connected_workers,
    tracking_connections
)

async def listen_for_jobs():

    pubsub.psubscribe(
        "worker_channel:*",
        "tracking:*"
    )

    while True:

        message = pubsub.get_message()

        if message and message["type"] == "pmessage":

            data = json.loads(message["data"])

            # Tracking Events
            if data["type"] == "LOCATION_UPDATE":

                worker_id = data["worker_id"]

                sockets = tracking_connections.get(
                    worker_id,
                    []
                )

                for socket in sockets:

                    await socket.send_json(data)

                continue

            # Job Events
            channel = message["channel"]

            worker_id = int(
                channel.split(":")[1]
            )

            websocket = connected_workers.get(
                worker_id
            )

            if websocket:

                await websocket.send_json(data)

        await asyncio.sleep(0.01)