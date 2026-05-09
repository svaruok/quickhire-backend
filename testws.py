import asyncio
import websockets

async def test():

    uri = "ws://127.0.0.1:8000/ws/1?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3b3JrZXJfaWQiOjEsInJvbGUiOiJ3b3JrZXIiLCJleHAiOjE3Nzg0MTY0NjB9.dSwz8GtaGe6aU8UsAxMCuKy6teMylu_WqQI5gIfuqnw"

    async with websockets.connect(uri) as websocket:

        await websocket.send("hello")

        response = await websocket.recv()

        print(response)

asyncio.run(test())