import asyncio

from app.redis_client import redis_client

async def monitor_worker_presence():

    while True:

        keys = redis_client.keys(
            "worker:*:status"
        )

        for key in keys:

            worker_id = key.split(":")[1]

            heartbeat = redis_client.get(
                f"worker:{worker_id}:heartbeat"
            )

            current_status = redis_client.get(
                f"worker:{worker_id}:status"
            )

            # Mark offline only once
            if (
                not heartbeat
                and current_status != "OFFLINE"
            ):

                redis_client.set(
                    f"worker:{worker_id}:status",
                    "OFFLINE"
                )

                print(
                    f"Worker {worker_id} offline"
                )

        await asyncio.sleep(5)