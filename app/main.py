
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="VEYDA FastAPI Starter Kit",
    description="Open-source FastAPI backend starter kit",
    version="0.1.0"
)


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
