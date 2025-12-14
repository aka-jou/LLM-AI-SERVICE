from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    
    DATABASE_URL: str = "mysql+pymysql://user:password@localhost:3306/bovara_ops_db"
    
    KMEANS_MODEL_PATH: str = "models/clustering"
    LSTM_MODEL_PATH: str = "models/forecasting"
    
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    DEBUG: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()