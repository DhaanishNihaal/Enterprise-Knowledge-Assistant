from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.postgres import engine
from app.database.mongodb import client as mongo_client
import logging

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing databases...")
    # Initialize Postgres
    # (Engine is created synchronously, but we can verify connection here if needed)
    
    # Initialize MongoDB (already initialized in mongodb.py, just logging)
    logger.info("MongoDB client ready.")
    
    # Initialize ChromaDB (if applicable)
    logger.info("ChromaDB client ready.")
    
    yield
    
    logger.info("Closing databases...")
    await engine.dispose()
    mongo_client.close()
