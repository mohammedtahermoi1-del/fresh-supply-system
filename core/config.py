import os

APP_NAME = "FreshSupply Core Workflow System"
APP_VERSION = "1.0.0"

DATABASE_URL = "sqlite:///./fresh_supply.db"

SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


class Roles:
    ADMIN = "admin"
    WAREHOUSE_MANAGER = "warehouse_manager"
    DRIVER = "driver"


ALL_ROLES = [Roles.ADMIN, Roles.WAREHOUSE_MANAGER, Roles.DRIVER]

EXPIRY_WARNING_DAYS = 3