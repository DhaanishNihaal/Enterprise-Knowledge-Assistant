import asyncio

from app.database.mongodb import client


async def test():
    try:
        await client.admin.command("ping")
        print("✅ MongoDB Connected Successfully!")
    except Exception as e:
        print("❌ MongoDB Connection Failed")
        print(e)


asyncio.run(test())