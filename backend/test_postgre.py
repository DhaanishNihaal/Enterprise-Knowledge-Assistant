from sqlalchemy import text

from app.database.postgres import engine

try:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    print("✅ PostgreSQL Connected Successfully!")
except Exception as e:
    print("❌ Connection Failed")
    print(e)