import os

class Settings:
    PROJECT_NAME: str = "ShopSphere - E-Commerce Backend"
    ENV: str = os.getenv("ENV", "dev")
    CORS_ORIGINS: str = os.getenv("CORS_ORIGINS", "*")
    
    # DB configuration: Default to local SQLite file
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./shopsphere.db")
    
    # DB Pool configuration (sensible defaults for MySQL/PostgreSQL in production)
    DB_POOL_SIZE: int = int(os.getenv("DB_POOL_SIZE", "20"))
    DB_MAX_OVERFLOW: int = int(os.getenv("DB_MAX_OVERFLOW", "10"))
    DB_POOL_RECYCLE: int = int(os.getenv("DB_POOL_RECYCLE", "3600"))
    DB_POOL_PRE_PING: bool = os.getenv("DB_POOL_PRE_PING", "True").lower() in ("true", "1", "yes")
    
    # JWT security settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "9a4f2c8d3b7a1e5f8c6b4d2e1a3f5c7b9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7       # 7 days

settings = Settings()

