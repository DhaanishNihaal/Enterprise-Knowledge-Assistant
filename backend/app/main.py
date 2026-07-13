from fastapi import FastAPI

from app.auth.router import router as auth_router
from app.workspace.router import router as workspace_router

from app.lifespan import lifespan

app = FastAPI(
    title="Enterprise Knowledge Agent",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(workspace_router)
@app.get("/")
def root():
    return {
        "message": "Enterprise Knowledge Agent Backend Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }