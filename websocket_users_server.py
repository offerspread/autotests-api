import asyncio
import websockets

async def echo(websocket):
    async for message in websocket:
        print(f"Получено сообщение от пользователя: {message}")

        for i in range(1, 6):
            response = f"{i} Сообщение пользователя: {message}"
            await websocket.send(response)

async def main():
    async with websockets.serve(echo, "localhost", 8765):
        print("Сервер запущен на ws://localhost:8765")
        await asyncio.Future()  # бесконечное ожидание

if __name__ == "__main__":
    asyncio.run(main())