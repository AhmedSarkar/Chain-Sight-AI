from fastapi import FastAPI

from app.config.settings import Settings
from app.routers import supplier_router

app = FastAPI(
    title = Settings.APP_NAME,
    description= "AI-powered Supply Chain Analytics Platform",
    version= Settings.APP_VERSION,
)

app.include_router(
    supplier_router.router
)

@app.get("/")
def root():
    return {
        "message": f"Welcome to {Settings.APP_NAME} 📊🚀",
        "version": Settings.APP_VERSION,
        "database": Settings.DATABASE_NAME,
        "status": "Backend is running successfully."
    }