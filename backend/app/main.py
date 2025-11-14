import os
import logging
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.api.intelligence_api import router as intelligence_router
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Competitive Intelligence Service",
    description="Advanced competitive analysis and market intelligence platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(intelligence_router, prefix="/api/intelligence", tags=["Intelligence"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Competitive Intelligence Service",
        "version": "1.0.0",
        "status": "running",
        "capabilities": [
            "GitHub scraping and analysis",
            "Feature gap detection",
            "Market trend analysis",
            "Competitive intelligence"
        ],
        "endpoints": {
            "intelligence": "/api/intelligence"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "competitive-intelligence",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info"
    )