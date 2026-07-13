from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Knowledge Agent"
)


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