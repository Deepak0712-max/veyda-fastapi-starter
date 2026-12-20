
from fastapi import FastAPI
from datetime import datetime, timezone
from app.routers.tasks import router as tasks_router


app = FastAPI(
    title="VEYDA FastAPI Starter Kit",
    description="Open-source FastAPI backend starter kit",
    version="0.1.0"
)

# Register the Tasks router after creating the app
app.include_router(tasks_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to VEYDA FastAPI Starter Kit",
        "status": "running",
        "version": "0.1.0"
    }



@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "VEYDA FastAPI Starter Kit"
    }


@app.get("/system/info")
def system_info():
    return {
        "application": "VEYDA FastAPI Starter Kit",
        "framework": "FastAPI",
        "version": "0.1.0",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
