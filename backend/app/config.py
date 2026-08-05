try:
    from pydantic_settings import BaseSettings
except ImportError:
    try:
        from pydantic import BaseSettings
    except ImportError:
        from pydantic.v1 import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Deepfake & Scam Detection Platform"
    API_V1_STR: str = "/api/v1"
    
    # Security & Auth
    JWT_SECRET: str = "super_secret_jwt_signing_key_change_in_production_32bytes_long"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
    # Database
    DATABASE_URL: str = "sqlite:///./deepdetect.db"
    
    # Cache & Broker
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Storage
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadminpassword"
    MINIO_SECURE: bool = False
    MINIO_BUCKET_NAME: str = "deepdetect-media"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
