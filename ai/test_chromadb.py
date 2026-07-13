from app.database.chroma import client

try:
    print(client.heartbeat())
    print("✅ ChromaDB Connected Successfully!")
except Exception as e:
    print(e)