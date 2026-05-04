import os

class Settings:
    API_KEY = os.getenv("API_KEY", "dev-secret-key")
    DATA_DIR = os.getenv("DATA_DIR", "data")
    AUDIT_LOG = os.getenv("AUDIT_LOG", "intents/audit_log.json")
    ENV = os.getenv("ENV", "development")

settings = Settings()
