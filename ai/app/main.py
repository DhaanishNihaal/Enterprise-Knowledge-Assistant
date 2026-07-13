from fastapi import FastAPI
from app.config import settings
from app.lifespan import lifespan
from app.auth.router import router as auth_router
from app.workspace.router import router as workspace_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

# CORS middleware if needed
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(workspace_router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Enterprise AI Service API"}
