import os
from pydantic import BaseModel

class Settings(BaseModel):
    # 应用基本信息
    app_name: str = os.getenv("APP_NAME", "RSOD Detection Platform")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    debug: bool = os.getenv("DEBUG", "true").lower() in ("true", "1", "yes")
    
    # PostgreSQL 配置
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "5432"))
    db_user: str = os.getenv("DB_USER", "rsod_user")
    db_password: str = os.getenv("DB_PASSWORD", "rsod_password")
    db_name: str = os.getenv("DB_NAME", "rsod_db")
    
    # Redis 配置
    redis_host: str = os.getenv("REDIS_HOST", "localhost")
    redis_port: int = int(os.getenv("REDIS_PORT", "6379"))
    redis_password: str = os.getenv("REDIS_PASSWORD", "")
    
    # MinIO 配置
    minio_endpoint: str = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    minio_access_key: str = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
    minio_secret_key: str = os.getenv("MINIO_SECRET_KEY", "minioadmin")
    minio_bucket: str = os.getenv("MINIO_BUCKET", "rsod-bucket")
    minio_secure: bool = os.getenv("MINIO_SECURE", "false").lower() in ("true", "1", "yes")
    
    # CORS 配置
    cors_origins: list = ["*"]

settings = Settings()
