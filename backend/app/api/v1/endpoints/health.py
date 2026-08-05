from fastapi import APIRouter
from app.config import settings
from app.services.detector_manifest import DetectorManifestService

router = APIRouter()

@router.get("/healthz", status_code=200)
async def health_check():
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": "1.0.0"
    }


@router.get("/capabilities", status_code=200)
async def capabilities():
    return DetectorManifestService.capability_matrix()
