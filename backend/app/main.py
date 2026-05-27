from fastapi import FastAPI, status
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.logging import logger
from app.services.model_loader import model_loader
from app.api.routes import predict, ai

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting up Plant Disease AI API...")
    model_loader.load_model()
    yield
    # Shutdown
    logger.info("Shutting down API...")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="API for classifying plant diseases and getting AI-generated treatment plans.",
    lifespan=lifespan
)

app.include_router(predict.router, prefix="/predict", tags=["Prediction"])
app.include_router(ai.router, prefix="/ai", tags=["AI Consultation"])

@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {"message": f"Welcome to the {settings.PROJECT_NAME}. Head over to /docs for the API documentation."}
