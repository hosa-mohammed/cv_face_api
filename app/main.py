from fastapi import FastAPI
from app.api.routes.detection import router as detection_router

app = FastAPI(title="CV Face Detection API")

app.include_router(detection_router, prefix="/api/v1", tags=["Face Detection"])


@app.get("/")
def root():
    return {"message": "CV Face Detection API is running"}