import os
from dotenv import load_dotenv
from loguru import logger

load_dotenv()

class Settings:
    def __init__(self):
        self.app_name = os.getenv("APP_NAME", "FastAPI Clean Architecture")
        self.app_version = os.getenv("APP_VERSION", "1.0.0")
        self.app_description = os.getenv("APP_DESCRIPTION", "API base seguindo Clean Architecture")
        self.secret_key = os.getenv("SECRET_KEY", "supersecretkey")
        self.algorithm = os.getenv("ALGORITHM", "HS256")
        self.access_token_expire_minutes = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        
        # Security settings
        self.cors_origins = self._parse_cors_origins()
        self.rate_limit_requests_per_minute = int(os.getenv("RATE_LIMIT_REQUESTS_PER_MINUTE", "60"))
    
    def _parse_cors_origins(self) -> list:
        """Parse CORS origins from environment variable"""
        origins_str = os.getenv("CORS_ORIGINS", '["http://localhost:3000"]')
        try:
            import json
            return json.loads(origins_str)
        except:
            return ["http://localhost:3000"]

def get_settings() -> Settings:
    return Settings()

def setup_logging():
    settings = get_settings()
    logger.remove()
    logger.add(
        "logs/app.log",
        rotation="10 MB",
        retention="10 days",
        level=settings.log_level,
        enqueue=True,
        backtrace=True,
        diagnose=True
    )