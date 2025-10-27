# app/core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 20
    
    # CHANGED: The @ in the password "Najih@786" has been URL-encoded to "Najih%40786"
    #DATABASE_URL: str = "mysql+pymysql://root:Najih%40786@localhost/ai_hiring"
    
    DATABASE_URL: str = "mysql+pymysql://root:12345@localhost/payoda"  # Update with your MySQL credentials
    REDIS_URL: str = "redis://localhost:6379"

settings = Settings()