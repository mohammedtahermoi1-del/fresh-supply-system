class Settings:
    PROJECT_NAME: str = "FreshSupply Core Workflow System"
    VERSION: str = "1.0.0"
    SECRET_KEY: str = "freshsupply-super-secret-key-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

settings = Settings()
