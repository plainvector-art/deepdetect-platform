from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.v1.router import api_router
from app.core.database import engine, Base

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="Enterprise AI Deepfake & Scam Detection Platform API"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup event to create tables if using SQLite/local dev
@app.on_event("startup")
async def on_startup():
    try:
        if engine.__class__.__name__ == "AsyncEngine":
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
        else:
            Base.metadata.create_all(bind=engine)
    except Exception:
        Base.metadata.create_all(bind=engine)

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/metrics", response_class=FastAPI.PlainTextResponse if hasattr(FastAPI, "PlainTextResponse") else None)
async def prometheus_metrics():
    """Prometheus & Grafana OpenTelemetry metrics export endpoint."""
    from fastapi.responses import PlainTextResponse
    from app.services.metrics import PrometheusMetricsCollector
    return PlainTextResponse(PrometheusMetricsCollector.generate_prometheus_format())

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
