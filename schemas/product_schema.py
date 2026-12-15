from pydantic import BaseModel, Field
from datetime import datetime

class ProductCreate(BaseModel):
    sku: str
    name: str
    category: str
    quantity: int = Field(..., ge=0)
    max_temperature: float
    expiry_date: datetime

class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    category: str
    quantity: int
    max_temperature: float
    expiry_date: datetime
    created_at: datetime
    class Config:
        from_attributes = True
