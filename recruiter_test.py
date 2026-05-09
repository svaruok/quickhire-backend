import asyncio
import websockets

async def test():

    uri = "ws://127.0.0.1:8000/recruiter/ws/1?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyZWNydWl0ZXJfaWQiOjEsInJvbGUiOiJyZWNydWl0ZXIiLCJleHAiOjE3Nzg0MTkzNzl9.4ajHee4Yna5xJHdBrhPsFLF09yaiYa2Aa0XB-LiaQe4"

    async with websockets.connect(uri) as websocket:

        print("Recruiter connected")

        while True:

            message = await websocket.recv()

            print(message)

asyncio.run(test())