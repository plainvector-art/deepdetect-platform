from fastapi import APIRouter
from app.api.v1.endpoints import auth, scans, health, reports, admin, threat_intel_endpoint, models

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(scans.router, prefix="/scans", tags=["Scans & Analysis"])
api_router.include_router(models.router, prefix="/models", tags=["AI Models & Standalone Inference"])
api_router.include_router(reports.router, prefix="/scans", tags=["Reports"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin & Diagnostics"])
api_router.include_router(threat_intel_endpoint.router, prefix="/threat-intel", tags=["Threat Intelligence"])

